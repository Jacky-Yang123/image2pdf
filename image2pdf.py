#!/usr/bin/env python3
"""
图片转PDF工具
将指定文件夹中的图片按名称排序合并为一个PDF文件

使用方法:
    python3 image2pdf.py <图片文件夹路径> <输出PDF文件名>
    
示例:
    python3 image2pdf.py ./images output.pdf
"""

import os
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("请先安装 Pillow 库: pip3 install Pillow")
    sys.exit(1)


def images_to_pdf(image_folder, output_pdf, image_extensions=None):
    """
    将文件夹中的图片合并为PDF
    
    Args:
        image_folder: 图片文件夹路径
        output_pdf: 输出PDF文件路径
        image_extensions: 要处理的图片扩展名列表
    """
    if image_extensions is None:
        image_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff', '.webp']
    
    # 获取文件夹中所有图片文件
    image_files = []
    folder_path = Path(image_folder)
    
    if not folder_path.exists():
        print(f"错误: 文件夹 '{image_folder}' 不存在")
        return False
    
    # 收集所有图片文件并按名称排序
    for ext in image_extensions:
        image_files.extend(sorted(folder_path.glob(f'*{ext}')))
        image_files.extend(sorted(folder_path.glob(f'*{ext.upper()}')))
    
    # 去重（避免大小写重复）
    seen = set()
    unique_files = []
    for f in image_files:
        if f.name.lower() not in seen:
            seen.add(f.name.lower())
            unique_files.append(f)
    
    image_files = sorted(unique_files, key=lambda x: x.name)
    
    if not image_files:
        print(f"错误: 文件夹 '{image_folder}' 中没有找到图片文件")
        return False
    
    print(f"找到 {len(image_files)} 张图片...")
    
    # 创建PDF
    images = []
    for img_path in image_files:
        try:
            img = Image.open(img_path)
            # 转换为RGB模式（PDF不支持RGBA）
            if img.mode in ('RGBA', 'P'):
                img = img.convert('RGB')
            images.append(img)
            print(f"  - 已加载: {img_path.name}")
        except Exception as e:
            print(f"  - 跳过 {img_path.name}: {e}")
    
    if not images:
        print("错误: 没有可用的图片")
        return False
    
    # 保存PDF
    images[0].save(
        output_pdf,
        save_all=True,
        append_images=images[1:],
        resolution=100.0,
        quality=95
    )
    
    print(f"✅ PDF已保存: {output_pdf}")
    return True


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        print("\n快速使用（当前目录所有图片）:")
        print("    python3 image2pdf.py ./ output.pdf")
        sys.exit(1)
    
    # 参数处理
    if len(sys.argv) >= 2:
        image_folder = sys.argv[1]
    else:
        image_folder = './'
    
    if len(sys.argv) >= 3:
        output_pdf = sys.argv[2]
    else:
        output_pdf = 'output.pdf'
    
    # 执行转换
    success = images_to_pdf(image_folder, output_pdf)
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
