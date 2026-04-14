# table_image_analysing

表画像から構造を検出し、OCRでテキストを抽出するツールです。

## 概要

表が含まれる画像を入力として、以下の2段階で処理を行います。

1. **表構造の検出** — OpenCVのハフ変換を用いて罫線を検出し、セル単位に分割
2. **OCRによるテキスト抽出** — Tesseract OCRで各セルの日本語テキストを読み取り

## 必要環境

- Python 3.x
- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract)（日本語言語データ `jpn` を含む）

### Pythonライブラリ

```
opencv-python
numpy
pyocr
Pillow
```

## インストール

```bash
# Tesseract OCRのインストール（Ubuntu/Debian）
sudo apt install tesseract-ocr tesseract-ocr-jpn

# Pythonライブラリのインストール
pip install opencv-python numpy pyocr Pillow
```

## 使い方

### 表構造の検出・セル分割

```bash
python extract_lines.py
```

入力画像から罫線を検出し、行ごとに分割した画像（`*_cut*.png`）と列ヘッダ付き画像（`*_cut_with_column*.png`）を出力します。

### OCRテキスト抽出

```bash
python OCR.py
```

分割済みのセル画像に対してOCRを実行し、抽出したテキストを標準出力に表示します。

## ファイル構成

```
├── extract_lines.py    # 罫線検出・セル分割スクリプト
├── OCR.py              # OCRテキスト抽出スクリプト
├── 表画像サンプル.PNG      # サンプル入力画像
└── README.md
```
