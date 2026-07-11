import json
import os
import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader, random_split
from transformers import BertTokenizer, BertForSequenceClassification, get_linear_schedule_with_warmup
from sklearn.metrics import classification_report
import numpy as np
import time

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print(f"使用设备: {device}")

SUBJECTS = ['数学', '英语', '物理', '语文', '化学', '生物', '历史', '地理', '政治', '专业课', '其他']
label_to_idx = {label: idx for idx, label in enumerate(SUBJECTS)}
idx_to_label = {idx: label for label, idx in label_to_idx.items()}

class SubjectDataset(Dataset):
    def __init__(self, data, tokenizer, max_len=128):
        self.data = data
        self.tokenizer = tokenizer
        self.max_len = max_len
    
    def __len__(self):
        return len(self.data)
    
    def __getitem__(self, idx):
        item = self.data[idx]
        text = item['text']
        label = label_to_idx[item['label']]
        
        encoding = self.tokenizer(
            text,
            truncation=True,
            padding='max_length',
            max_length=self.max_len,
            return_tensors='pt'
        )
        
        return {
            'input_ids': encoding['input_ids'].flatten(),
            'attention_mask': encoding['attention_mask'].flatten(),
            'label': torch.tensor(label, dtype=torch.long)
        }

def train_model():
    with open('data/train_data.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print(f"总样本数: {len(data)}")
    
    np.random.shuffle(data)
    train_size = int(0.8 * len(data))
    val_size = len(data) - train_size
    train_data, val_data = random_split(data, [train_size, val_size])
    
    print(f"训练集: {train_size} 条")
    print(f"验证集: {val_size} 条")
    
    tokenizer = BertTokenizer.from_pretrained('bert-base-chinese')
    
    train_dataset = SubjectDataset(train_data, tokenizer)
    val_dataset = SubjectDataset(val_data, tokenizer)
    
    train_loader = DataLoader(train_dataset, batch_size=8, shuffle=True)
    val_loader = DataLoader(val_dataset, batch_size=8, shuffle=False)
    
    model = BertForSequenceClassification.from_pretrained(
        'bert-base-chinese',
        num_labels=len(SUBJECTS)
    )
    model = model.to(device)
    
    optimizer = torch.optim.AdamW(model.parameters(), lr=2e-5)
    total_steps = len(train_loader) * 5
    scheduler = get_linear_schedule_with_warmup(
        optimizer,
        num_warmup_steps=0,
        num_training_steps=total_steps
    )
    
    loss_fn = nn.CrossEntropyLoss().to(device)
    
    best_acc = 0
    os.makedirs('models', exist_ok=True)
    
    for epoch in range(5):
        print(f"\n=== Epoch {epoch + 1}/5 ===")
        start_time = time.time()
        
        model.train()
        train_loss = 0
        train_correct = 0
        
        for batch in train_loader:
            optimizer.zero_grad()
            
            input_ids = batch['input_ids'].to(device)
            attention_mask = batch['attention_mask'].to(device)
            labels = batch['label'].to(device)
            
            outputs = model(
                input_ids=input_ids,
                attention_mask=attention_mask,
                labels=labels
            )
            
            loss = outputs.loss
            logits = outputs.logits
            
            train_loss += loss.item()
            preds = torch.argmax(logits, dim=1)
            train_correct += (preds == labels).sum().item()
            
            loss.backward()
            optimizer.step()
            scheduler.step()
        
        train_loss /= len(train_loader)
        train_acc = train_correct / len(train_dataset)
        
        model.eval()
        val_loss = 0
        val_correct = 0
        all_preds = []
        all_labels = []
        
        with torch.no_grad():
            for batch in val_loader:
                input_ids = batch['input_ids'].to(device)
                attention_mask = batch['attention_mask'].to(device)
                labels = batch['label'].to(device)
                
                outputs = model(
                    input_ids=input_ids,
                    attention_mask=attention_mask,
                    labels=labels
                )
                
                loss = outputs.loss
                logits = outputs.logits
                
                val_loss += loss.item()
                preds = torch.argmax(logits, dim=1)
                val_correct += (preds == labels).sum().item()
                
                all_preds.extend(preds.cpu().numpy())
                all_labels.extend(labels.cpu().numpy())
        
        val_loss /= len(val_loader)
        val_acc = val_correct / len(val_dataset)
        
        epoch_time = time.time() - start_time
        
        print(f"训练损失: {train_loss:.4f}, 训练准确率: {train_acc:.4f}")
        print(f"验证损失: {val_loss:.4f}, 验证准确率: {val_acc:.4f}")
        print(f"耗时: {epoch_time:.2f}秒")
        
        if val_acc > best_acc:
            best_acc = val_acc
            model.save_pretrained('models/bert_subject_classifier')
            tokenizer.save_pretrained('models/bert_subject_classifier')
            print(f"新的最佳模型已保存，准确率: {best_acc:.4f}")
    
    print("\n训练完成！")
    print(f"最佳验证准确率: {best_acc:.4f}")
    
    print("\n分类报告:")
    print(classification_report(
        all_labels,
        all_preds,
        target_names=SUBJECTS,
        digits=4
    ))

if __name__ == '__main__':
    train_model()