import os
import re

filepath = r"c:\Users\respe\OneDrive\Desktop\12334\index.html"
with open(filepath, 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Remove all local blue lines from slides using regex to match variations in whitespace
html = re.sub(r'^[ \t]*<div class="absolute top-0 left-0 w-full h-3 bg-blue-800 z-20"></div>[ \t]*\n?', '', html, flags=re.MULTILINE)

# 2. Add ONE global blue line inside presentation-container (if not already added)
target_container = '<div id="presentation-container">'
global_line = '<div id="presentation-container">\n        <div class="absolute top-0 left-0 w-full h-3 bg-blue-800 z-[100] shadow-sm"></div>'
if global_line not in html:
    html = html.replace(target_container, global_line)

# 3. Update CSS for maximally smooth transitions (no scaling, hardware acceleration)
old_css = """        /* SMOOTH SLIDE TRANSITIONS */
        .slide-wrapper {
            transition: opacity 0.8s cubic-bezier(0.25, 1, 0.5, 1), transform 0.8s cubic-bezier(0.25, 1, 0.5, 1) !important;
            transform: translateX(100%); 
        }
        .slide-wrapper.slide-prev {
            transform: translateX(-30%) scale(0.9);
        }
        .slide-wrapper.slide-next {
            transform: translateX(100%);
        }
        .slide-wrapper.active-slide { 
            transform: translateX(0) scale(1);
        }"""

new_css = """        /* SMOOTH SLIDE TRANSITIONS */
        .slide-wrapper {
            transition: opacity 0.6s ease-out, transform 0.6s ease-out !important;
            transform: translateX(100%); 
            will-change: transform, opacity;
            backface-visibility: hidden;
            transform-style: preserve-3d;
        }
        .slide-wrapper.slide-prev {
            transform: translateX(-20%);
        }
        .slide-wrapper.slide-next {
            transform: translateX(100%);
        }
        .slide-wrapper.active-slide { 
            transform: translateX(0);
        }"""

html = html.replace(old_css, new_css)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated successfully")
