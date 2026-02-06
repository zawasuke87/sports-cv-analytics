import torch
from ultralytics import YOLO

# GPUが認識されているか確認
print(f"Using Device: {'CUDA' if torch.cuda.is_available() else 'CPU'}")

# モデルのロード
model = YOLO("yolov10n.pt")

# テスト実行（サンプル画像に対して）
# 実行後、'runs/detect/predict' フォルダに結果が保存されます
results = model.predict(source="https://ultralytics.com/images/bus.jpg", save=True)
print("Setup Complete!")