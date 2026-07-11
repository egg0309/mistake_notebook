@echo off
set FLAGS_use_pir_api=false
set FLAGS_enable_pir_api=false
set PADDLE_DISABLE_ONE_DNN=true
set CUDA_VISIBLE_DEVICES=-1
set KMP_DUPLICATE_LIB_OK=TRUE
C:\Users\21549\anaconda3\python.exe app.py