import cv2
from ultralytics import YOLO
from collections import defaultdict
import numpy as np

# モデルのロード
model = YOLO("yolov10n.pt")

# 軌跡保存用の辞書 (IDをキーにして座標リストを保存)
track_history = defaultdict(lambda: [])

# 動画の読み込み
video_path = "data/sample_sports.mp4"
cap = cv2.VideoCapture(video_path)

# 保存設定
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('data/sports_analytics_output.mp4', fourcc, 30, (int(cap.get(3)), int(cap.get(4))))

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    # YOLOv10 + ByteTrack で推論
    results = model.track(frame, persist=True, tracker="bytetrack.yaml", classes=[0, 32], verbose=False)

    if results[0].boxes.id is not None:
        boxes = results[0].boxes.xywh.cpu().numpy()
        track_ids = results[0].boxes.id.int().cpu().tolist()

        # 描画処理
        for box, track_id in zip(boxes, track_ids):
            x, y, w, h = box
            track = track_history[track_id]
            track.append((float(x), float(y + h/2)))  # 足元の座標を保存
            if len(track) > 30:  # 直近30フレーム分のみ保持
                track.pop(0)

            # 軌跡の線を引く
            points = np.hstack(track).astype(np.int32).reshape((-1, 1, 2))
            cv2.polylines(frame, [points], isClosed=False, color=(0, 255, 255), thickness=2)

    # 結果の表示と保存
    cv2.imshow("Sports Analytics - Trajectory Tracking", frame)
    out.write(frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
out.release()
cv2.destroyAllWindows()