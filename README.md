# Image to PDF Converter

将指定文件夹中的图片按名称排序合并为一个PDF文件。

## 安装依赖

```bash
pip3 install Pillow
```

## 使用方法

```bash
python3 image2pdf.py <图片文件夹路径> <输出PDF文件名>
```

### 示例

```bash
# 将当前目录所有图片合并为 output.pdf
python3 image2pdf.py ./ output.pdf

# 将 images 文件夹中的图片合并为 myfile.pdf
python3 image2pdf.py ./images myfile.pdf
```

## 支持的图片格式

- JPG / JPEG
- PNG
- BMP
- GIF
- TIFF
- WebP

## 功能特点

- ✅ 按文件名自动排序
- ✅ 支持多种图片格式
- ✅ 简单易用的命令行界面
- ✅ 自动转换RGBA为RGB模式

---
*Made with ❤️ by Joy*
