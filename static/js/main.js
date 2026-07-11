document.addEventListener('DOMContentLoaded', function() {
    console.log('marked available:', typeof marked !== 'undefined');
    
    document.addEventListener('click', function(e) {
        if (e.target.classList.contains('generate-suggestion-btn')) {
            var id = e.target.dataset.id;
            var btn = e.target;
            
            btn.disabled = true;
            btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> 生成中...';
            
            fetch(`/generate_suggestion/${id}`, { method: 'POST' })
                .then(res => res.json())
                .then(data => {
                    if (data.success) {
                        var suggestionHtml = '';
                        if (data.suggestion.includes('API请求失败') || data.suggestion.includes('请配置')) {
                            suggestionHtml = '<p>' + data.suggestion + '</p>';
                        } else {
                            suggestionHtml = data.suggestion;
                        }
                        btn.parentElement.innerHTML = `
                            <div class="bg-primary bg-opacity-10 p-3 rounded markdown-body">
                                <h5>AI复习建议</h5>
                                ${suggestionHtml}
                            </div>
                        `;
                    } else {
                        btn.disabled = false;
                        btn.innerHTML = '<i class="fas fa-robot"></i> 生成复习建议';
                        alert('生成失败: ' + data.error);
                    }
                })
                .catch(err => {
                    btn.disabled = false;
                    btn.innerHTML = '<i class="fas fa-robot"></i> 生成复习建议';
                    alert('生成失败');
                });
        }
        
        if (e.target.classList.contains('edit-btn')) {
            var id = e.target.dataset.id;
            fetch(`/mistakes/${id}`)
                .then(res => res.json())
                .then(data => {
                    var modalContent = document.getElementById('modalContent');
                    modalContent.innerHTML = `
                        <form id="editForm">
                            <input type="hidden" name="id" value="${data.id}">
                            <div class="mb-3">
                                <label class="form-label">识别文本</label>
                                <textarea class="form-control" name="ocr_text" rows="5">${data.ocr_text}</textarea>
                            </div>
                            <div class="row g-3 mb-3">
                                <div class="col-md-4">
                                    <label class="form-label">学科</label>
                                    <select class="form-select" name="subject">
                                        <option value="数学" ${data.subject == '数学' ? 'selected' : ''}>数学</option>
                                        <option value="英语" ${data.subject == '英语' ? 'selected' : ''}>英语</option>
                                        <option value="专业课" ${data.subject == '专业课' ? 'selected' : ''}>专业课</option>
                                        <option value="物理" ${data.subject == '物理' ? 'selected' : ''}>物理</option>
                                        <option value="语文" ${data.subject == '语文' ? 'selected' : ''}>语文</option>
                                        <option value="其他" ${data.subject == '其他' ? 'selected' : ''}>其他</option>
                                    </select>
                                </div>
                                <div class="col-md-4">
                                    <label class="form-label">错误类型</label>
                                    <select class="form-select" name="error_type">
                                        <option value="计算错误" ${data.error_type == '计算错误' ? 'selected' : ''}>计算错误</option>
                                        <option value="概念不清" ${data.error_type == '概念不清' ? 'selected' : ''}>概念不清</option>
                                        <option value="审题失误" ${data.error_type == '审题失误' ? 'selected' : ''}>审题失误</option>
                                        <option value="方法不当" ${data.error_type == '方法不当' ? 'selected' : ''}>方法不当</option>
                                        <option value="其他" ${data.error_type == '其他' ? 'selected' : ''}>其他</option>
                                    </select>
                                </div>
                                <div class="col-md-4">
                                    <label class="form-label">难度</label>
                                    <select class="form-select" name="difficulty">
                                        <option value="简单" ${data.difficulty == '简单' ? 'selected' : ''}>简单</option>
                                        <option value="中等" ${data.difficulty == '中等' ? 'selected' : ''}>中等</option>
                                        <option value="困难" ${data.difficulty == '困难' ? 'selected' : ''}>困难</option>
                                    </select>
                                </div>
                            </div>
                            <div class="mb-3">
                                <label class="form-label">关键词</label>
                                <input type="text" class="form-control" name="keywords" value="${data.keywords}">
                            </div>
                            <button type="submit" class="btn btn-primary">保存修改</button>
                        </form>
                    `;
                    
                    document.getElementById('editForm').addEventListener('submit', function(e) {
                        e.preventDefault();
                        var formData = new FormData(this);
                        var submitData = {};
                        formData.forEach((value, key) => {
                            submitData[key] = value;
                        });
                        
                        fetch(`/update_mistake/${id}`, {
                            method: 'POST',
                            headers: { 'Content-Type': 'application/json' },
                            body: JSON.stringify(submitData)
                        })
                        .then(res => res.json())
                        .then(result => {
                            if (result.success) {
                                alert('修改成功！');
                                location.reload();
                            } else {
                                alert('修改失败: ' + result.error);
                            }
                        });
                    });
                });
        }
    });
});