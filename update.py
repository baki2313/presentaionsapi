import re
import os

filepath = 'index.html'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

new_style = """
    <style>
        :root {
            --glass-bg: rgba(255, 255, 255, 0.05);
            --glass-border: rgba(255, 255, 255, 0.1);
            --glass-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
        }
        body { 
            margin: 0; padding: 0; 
            background: #0f172a; 
            background-image: 
                radial-gradient(circle at 15% 50%, rgba(56, 189, 248, 0.15) 0%, transparent 50%),
                radial-gradient(circle at 85% 30%, rgba(129, 140, 248, 0.15) 0%, transparent 50%);
            display: flex; justify-content: center; align-items: center; 
            min-height: 100vh; overflow: hidden;
            color: #f8fafc;
        }
        
        #presentation-container {
            width: 100%; max-width: 1920px; aspect-ratio: 16 / 9;
            position: relative; 
            box-shadow: 0 25px 50px -12px rgba(0,0,0,0.5);
            background: rgba(15, 23, 42, 0.6);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            overflow: hidden;
        }

        /* Animated background blobs */
        .blob {
            position: absolute; filter: blur(80px); z-index: 0; opacity: 0.5;
            animation: float 20s infinite alternate ease-in-out;
            pointer-events: none;
        }
        .blob-1 { top: -10%; left: -10%; width: 50%; height: 50%; background: #3b82f6; }
        .blob-2 { bottom: -10%; right: -10%; width: 60%; height: 40%; background: #8b5cf6; animation-delay: -5s; }
        .blob-3 { top: 40%; left: 40%; width: 40%; height: 40%; background: #06b6d4; animation-delay: -10s; }
        
        @keyframes float {
            0% { transform: translate(0, 0) scale(1); }
            50% { transform: translate(5%, 10%) scale(1.1); }
            100% { transform: translate(-5%, 5%) scale(0.9); }
        }

        .slide-wrapper {
            position: absolute; top: 0; left: 0; width: 100%; height: 100%;
            display: flex; flex-direction: column; 
            font-family: 'Open Sans', sans-serif;
            opacity: 0; visibility: hidden; pointer-events: none;
            transition: opacity 0.8s cubic-bezier(0.25, 1, 0.5, 1), transform 0.8s cubic-bezier(0.25, 1, 0.5, 1), filter 0.8s ease;
            transform: scale(0.95) translateY(20px);
            filter: blur(10px);
            z-index: 1;
        }
        
        .slide-wrapper.active-slide { 
            opacity: 1; visibility: visible; pointer-events: auto;
            transform: scale(1) translateY(0);
            filter: blur(0);
            z-index: 10;
        }
        
        .font-header { font-family: 'Montserrat', sans-serif; }
        
        .glass-panel {
            background: rgba(30, 41, 59, 0.4);
            backdrop-filter: blur(16px);
            border: 1px solid rgba(255, 255, 255, 0.05);
            box-shadow: 0 4px 30px rgba(0, 0, 0, 0.1);
        }
        
        .glass-card {
            background: linear-gradient(145deg, rgba(255,255,255,0.06) 0%, rgba(255,255,255,0.01) 100%);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-top: 1px solid rgba(255, 255, 255, 0.15);
            border-left: 1px solid rgba(255, 255, 255, 0.15);
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.2);
            transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        }
        
        .glass-card:hover {
            transform: translateY(-8px) scale(1.02);
            box-shadow: 0 15px 45px 0 rgba(0, 0, 0, 0.3);
            border: 1px solid rgba(255, 255, 255, 0.2);
            background: linear-gradient(145deg, rgba(255,255,255,0.1) 0%, rgba(255,255,255,0.02) 100%);
        }

        .text-gradient {
            background: linear-gradient(135deg, #60a5fa, #c084fc, #34d399);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }

        .animate-fade-up { opacity: 0; transform: translateY(30px); filter: blur(5px); transition: all 0.8s cubic-bezier(0.2, 0.8, 0.2, 1); }
        .active-slide .animate-fade-up { opacity: 1; transform: translateY(0); filter: blur(0); }
        
        .delay-100 { transition-delay: 0.1s; }
        .delay-200 { transition-delay: 0.2s; }
        .delay-300 { transition-delay: 0.3s; }
        .delay-400 { transition-delay: 0.4s; }
        .delay-500 { transition-delay: 0.5s; }
        
        #progress-bar {
            position: absolute; bottom: 0; left: 0; height: 4px; 
            background: linear-gradient(90deg, #3b82f6, #8b5cf6, #06b6d4);
            transition: width 0.4s ease; z-index: 50;
            box-shadow: 0 0 10px rgba(59, 130, 246, 0.5);
        }

        /* Overriding specific tailwind colors for glass mode */
        img { border-radius: 8px; }
        .bg-slate-50 { background-color: rgba(255,255,255,0.8) !important; mix-blend-mode: normal; } /* keep images visible */
    </style>
"""

content = re.sub(r'<style>.*?</style>', new_style, content, flags=re.DOTALL)

blobs = """
    <div class="blob blob-1"></div>
    <div class="blob blob-2"></div>
    <div class="blob blob-3"></div>
    <div id="progress-bar" style="width: 0%;"></div>
"""
content = content.replace('<div id="presentation-container">', '<div id="presentation-container">' + blobs)

# Replace precise tailwind classes
replacements = {
    r'\bbg-white/95\b': 'glass-card',
    r'\bbg-white/90\b': 'glass-panel',
    r'\bbg-white\b(?!/|,)': 'glass-card',
    r'\bacademic-grid\b': '',
    r'\btext-slate-900\b': 'text-white text-gradient',
    r'\btext-slate-800\b': 'text-slate-50',
    r'\btext-slate-700\b': 'text-slate-200',
    r'\btext-slate-600\b': 'text-slate-300',
    r'\btext-slate-500\b': 'text-slate-400',
    r'\btext-slate-400\b': 'text-slate-500',
    r'\bborder-slate-200\b': 'border-white/10',
    r'\bborder-slate-100\b': 'border-white/5',
    r'\bbg-blue-50\b(?!/)': 'bg-blue-900/30 border border-blue-400/20 shadow-[0_0_15px_rgba(59,130,246,0.2)]',
    r'\bbg-blue-100\b': 'bg-blue-800/40 border border-blue-400/30',
    r'\bbg-blue-800\b': 'bg-blue-600/80',
    r'\btext-blue-900\b': 'text-blue-300 font-bold drop-shadow-[0_0_8px_rgba(147,197,253,0.5)]',
    r'\btext-blue-800\b': 'text-blue-400',
    r'\btext-blue-600\b': 'text-blue-500',
    r'\bbg-red-50\b': 'bg-red-900/30 border border-red-500/20 shadow-[0_0_15px_rgba(239,68,68,0.2)]',
    r'\bbg-red-100\b': 'bg-red-800/40',
    r'\btext-red-700\b': 'text-red-400',
    r'\btext-red-600\b': 'text-red-500',
    r'\btext-red-800\b': 'text-red-300',
    r'\btext-red-900\b': 'text-red-200',
    r'\bbg-green-50\b': 'bg-green-900/30 border border-green-500/20 shadow-[0_0_15px_rgba(34,197,94,0.2)]',
    r'\bbg-green-100\b': 'bg-green-800/40',
    r'\btext-green-800\b': 'text-green-300',
    r'\btext-green-600\b': 'text-green-500',
    r'\btext-green-900\b': 'text-green-200',
    r'\bbg-slate-900\b': 'bg-slate-900/80 backdrop-blur-md',
    r'\bborder-l-8\b': 'border-l-[6px] rounded-l-sm',
    r'\bbg-gradient-to-r from-white to-blue-50\b': 'glass-card bg-gradient-to-br from-blue-900/30 to-purple-900/30 border-blue-400/20',
}

for pattern, repl in replacements.items():
    content = re.sub(pattern, repl, content)

# Some specific tweaks for image background (we kept .bg-slate-50 white-ish in CSS, but let's change its class name for images so they stay white)
# Actually, the python script replaced bg-slate-50 with 'bg-blue-900/30...' Wait, no I didn't replace bg-slate-50 globally in the dict above. 
# Let me add a replacement for bg-slate-50 that isn't for images. Wait, images have bg-slate-50.
# I'll replace `bg-slate-50 rounded-xl overflow-hidden` with `bg-white/90 rounded-xl overflow-hidden backdrop-blur-sm` for image wrappers.
content = content.replace('bg-slate-50 rounded-xl overflow-hidden', 'bg-white/95 rounded-xl overflow-hidden')
# For the rest of bg-slate-50
content = re.sub(r'\bbg-slate-50\b(?!/)', 'bg-slate-800/40 backdrop-blur-sm border border-slate-600/30', content)

new_script = """
    <script>
        let currentSlide = 0;
        const slides = document.querySelectorAll('.slide-wrapper');
        const progressBar = document.getElementById('progress-bar');

        function showSlide(index) {
            slides.forEach(slide => slide.classList.remove('active-slide'));
            if (index >= slides.length) currentSlide = 0;
            if (index < 0) currentSlide = slides.length - 1;
            slides[currentSlide].classList.add('active-slide');
            updateProgress();
        }

        function updateProgress() {
            if(slides.length <= 1) return;
            const progress = (currentSlide / (slides.length - 1)) * 100;
            if(progressBar) progressBar.style.width = progress + '%';
        }

        function nextSlide() { currentSlide++; showSlide(currentSlide); }
        function prevSlide() { currentSlide--; showSlide(currentSlide); }

        document.addEventListener('keydown', (e) => {
            if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'PageDown') {
                e.preventDefault();
                nextSlide();
            }
            if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
                e.preventDefault();
                prevSlide();
            }
        });
        
        // Touch events for mobile
        let touchstartX = 0;
        let touchendX = 0;
        document.addEventListener('touchstart', e => { touchstartX = e.changedTouches[0].screenX; }, {passive: true});
        document.addEventListener('touchend', e => {
            touchendX = e.changedTouches[0].screenX;
            if (touchendX < touchstartX - 50) nextSlide();
            if (touchendX > touchstartX + 50) prevSlide();
        }, {passive: true});

        // Initialize
        updateProgress();
    </script>
"""

content = re.sub(r'<script>.*?</script>', new_script, content, flags=re.DOTALL)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print("Updated index.html successfully.")
