# Real-time Sports Analytics Pipeline
### ⚽ YOLOv10 + ByteTrack with Trajectory Mapping

[![Python](https://img.shields.io/badge/python-3.10-blue.svg)](https://www.python.org/)
[![Ultralytics](https://img.shields.io/badge/ultralytics-YOLOv10-red.svg)](https://github.com/ultralytics/ultralytics)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 📌 Overview / 概要
This project implements a high-performance sports video analysis pipeline using **YOLOv10** for object detection and **ByteTrack** for robust multi-object tracking (MOT). 

本プロジェクトは、最新の物体検出モデル**YOLOv10**と、堅牢な追跡アルゴリズム**ByteTrack**を組み合わせたスポーツ映像解析パイプラインです。

---

## 🌟 Key Features / 特徴

- **State-of-the-Art Detection**: Leveraging YOLOv10 for real-time inference without NMS overhead.
- **Robust Tracking**: Utilizing ByteTrack to maintain consistent Player IDs even during occlusions and rapid movements.
- **Motion Visualization**: Real-time trajectory mapping for tactical and kinesiological analysis.
- **Kinesiology-Integrated Insight**: Designed with a background in physical education and sports science to bridge the gap between CV data and coaching insights.

- **最新の物体検出**: NMS（非最大値抑制）を必要としないYOLOv10を採用し、高速な推論を実現。
- **堅牢な追跡**: 選手の交差や激しい動きの中でもIDを維持するByteTrackを実装。
- **動作の可視化**: 選手の足元に軌跡（Trajectory）を描画し、戦術解析や動作分析を容易に。
- **ドメイン知識との融合**: 身体運動科学の専門知見を活かし、数値データをいかにコーチングに活用するかを意識した設計。

---

## 🎥 Demo / デモ
![Project Demo](data/demo.gif) 

---

## 🚀 Tech Stack / 技術スタック
- **Language**: Python 3.10
- **DL Framework**: PyTorch
- **CV Library**: Ultralytics (YOLOv10), OpenCV
- **Data Handling**: NumPy, Pandas

---

## 🔧 Installation & Usage / セットアップと実行

### Prerequisites
- Python 3.10+
- NVIDIA GPU (Optional but recommended)

### Setup
```bash
git clone [https://github.com/YOUR_USERNAME/sports-cv-analytics.git](https://github.com/YOUR_USERNAME/sports-cv-analytics.git)
cd sports-cv-analytics
conda create -n sports-cv python=3.10 -y
conda activate sports-cv
pip install -r requirements.txt
