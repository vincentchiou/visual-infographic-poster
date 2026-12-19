"""
全版電影海報資訊圖 (visual-infographic-poster) Playwright 向量渲染核心腳本
支援滿版大圖、毛玻璃 HUD (Glassmorphism)、老花友善字級與 1:1 A4 向量輸出
"""
import sys
import os
from playwright.sync_api import sync_playwright

def render_poster(html_path, output_png_path=None, output_pdf_path=None):
    if not os.path.exists(html_path):
        print(f"Error: HTML file {html_path} does not exist.")
        return False

    if output_png_path is None:
        output_png_path = html_path.replace(".html", ".png")
    if output_pdf_path is None:
        output_pdf_path = html_path.replace(".html", ".pdf")

    with sync_playwright() as p:
        browser = p.chromium.launch()
        # 1200 x 1697 是精準 A4 (1:1.4142) 寬高比，配合 2x 超取樣可達 2400x3394 高畫質
        page = browser.new_page(viewport={"width": 1200, "height": 1697}, device_scale_factor=2)
        page.goto("file:///" + os.path.abspath(html_path).replace("\\", "/"))
        page.wait_for_timeout(2000)

        # 輸出高解析 PNG
        page.screenshot(path=output_png_path, full_page=True)
        print(f"[Success] Exported PNG: {output_png_path}")

        # 輸出 1:1 A4 向量無邊界 PDF
        page.pdf(
            path=output_pdf_path,
            width="210mm",
            height="297mm",
            print_background=True,
            margin={"top": "0", "bottom": "0", "left": "0", "right": "0"}
        )
        print(f"[Success] Exported PDF: {output_pdf_path}")

        browser.close()
    return True

if __name__ == "__main__":
    if len(sys.argv) > 1:
        render_poster(sys.argv[1])
    else:
        print("Usage: python render_poster.py <path_to_html>")
