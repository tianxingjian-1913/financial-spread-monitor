#!/usr/bin/env python3
"""
生成 PWA 图标的 Python 脚本
需要安装: pip install cairosvg pillow

或者使用在线工具:
https://realfavicongenerator.net/
https://www.pwabuilder.com/imageGenerator
"""

import os
from pathlib import Path

# 图标尺寸列表
SIZES = [32, 72, 96, 128, 144, 152, 192, 384, 512]

def generate_icons_with_pillow():
    """使用 Pillow 生成图标"""
    try:
        from PIL import Image, ImageDraw
        
        icons_dir = Path(__file__).parent / "icons"
        icons_dir.mkdir(exist_ok=True)
        
        for size in SIZES:
            # 创建图像
            img = Image.new('RGBA', (size, size), (10, 14, 23, 255))
            draw = ImageDraw.Draw(img)
            
            # 绘制渐变背景
            for y in range(size):
                ratio = y / size
                r = int(10 + (26 - 10) * ratio)
                g = int(14 + (35 - 14) * ratio)
                b = int(23 + (50 - 23) * ratio)
                draw.line([(0, y), (size, y)], fill=(r, g, b, 255))
            
            # 绘制网格线
            grid_color = (0, 255, 136, 25)  # 半透明绿色
            for i in range(1, 4):
                pos = int(size * i / 4)
                draw.line([(0, pos), (size, pos)], fill=grid_color, width=1)
                draw.line([(pos, 0), (pos, size)], fill=grid_color, width=1)
            
            # 绘制曲线
            points = []
            for x in range(int(size * 0.15), int(size * 0.85)):
                progress = (x - size * 0.15) / (size * 0.7)
                y = size * 0.75 - progress * progress * size * 0.5
                points.append((x, int(y)))
            
            if len(points) > 1:
                # 绘制线条
                for i in range(len(points) - 1):
                    draw.line([points[i], points[i+1]], 
                             fill=(0, 255, 136, 255), width=max(2, size // 64))
                
                # 绘制数据点
                dot_radius = max(3, size // 32)
                for point in [points[0], points[len(points)//3], 
                             points[2*len(points)//3], points[-1]]:
                    draw.ellipse([point[0]-dot_radius, point[1]-dot_radius,
                                 point[0]+dot_radius, point[1]+dot_radius],
                                fill=(0, 212, 255, 255))
            
            # 绘制 F 字母
            try:
                font_size = size // 3
                # 尝试使用系统字体
                try:
                    from PIL import ImageFont
                    font = ImageFont.truetype("arial.ttf", font_size)
                except:
                    font = ImageFont.load_default()
                
                text = "F"
                bbox = draw.textbbox((0, 0), text, font=font)
                text_width = bbox[2] - bbox[0]
                text_height = bbox[3] - bbox[1]
                x = (size - text_width) // 2
                y = size - int(size * 0.25) - text_height // 2
                draw.text((x, y), text, fill=(0, 255, 136, 60), font=font)
            except Exception as e:
                print(f"绘制文字失败: {e}")
            
            # 保存图像
            img.save(icons_dir / f"icon-{size}.png", "PNG")
            print(f"✅ 生成 icon-{size}.png")
        
        print(f"\n🎉 所有图标已生成到 {icons_dir}")
        
    except ImportError:
        print("❌ 需要安装 Pillow: pip install pillow")
        print("\n备选方案:")
        print("1. 使用在线工具: https://realfavicongenerator.net/")
        print("2. 使用 SVG 文件直接作为图标")
        return False
    
    return True

def generate_simple_icons():
    """生成简单的纯色图标作为备选"""
    try:
        from PIL import Image, ImageDraw
        
        icons_dir = Path(__file__).parent / "icons"
        icons_dir.mkdir(exist_ok=True)
        
        for size in SIZES:
            img = Image.new('RGBA', (size, size), (10, 14, 23, 255))
            draw = ImageDraw.Draw(img)
            
            # 绘制圆角矩形背景
            corner_radius = size // 6
            draw.rounded_rectangle([0, 0, size-1, size-1], 
                                   radius=corner_radius,
                                   fill=(10, 14, 23, 255))
            
            # 绘制 F 字母
            try:
                from PIL import ImageFont
                font_size = int(size * 0.6)
                try:
                    font = ImageFont.truetype("arial.ttf", font_size)
                except:
                    font = ImageFont.load_default()
                
                text = "F"
                bbox = draw.textbbox((0, 0), text, font=font)
                text_width = bbox[2] - bbox[0]
                text_height = bbox[3] - bbox[1]
                x = (size - text_width) // 2
                y = (size - text_height) // 2
                
                # 绘制渐变文字效果
                draw.text((x, y), text, fill=(0, 255, 136, 255), font=font)
            except:
                # 如果文字绘制失败，绘制一个简单的图形
                center = size // 2
                radius = size // 3
                draw.ellipse([center-radius, center-radius,
                             center+radius, center+radius],
                            fill=(0, 255, 136, 255))
            
            img.save(icons_dir / f"icon-{size}.png", "PNG")
            print(f"✅ 生成 icon-{size}.png")
        
        return True
    except ImportError:
        return False

if __name__ == "__main__":
    print("🎨 PWA 图标生成器\n")
    
    # 尝试生成完整图标
    if not generate_icons_with_pillow():
        print("\n尝试生成简单图标...")
        if not generate_simple_icons():
            print("\n请手动生成图标:")
            print("1. 访问 https://realfavicongenerator.net/")
            print("2. 上传 icons/icon.svg")
            print("3. 下载生成的图标包")
            print("4. 解压到 icons/ 目录")