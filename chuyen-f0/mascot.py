# Linh vật nến tím (dựng lại 01/12/2026 theo hình các tập 3–12). Dùng trong viewBox "-160 -320 320 620", gradient id="cg".
# Để chạy storylib.py: cp chuyen-f0/mascot.py /home/claude/post/mascot.py
def candle(x=0, y=0, s=1, mood='cool'):
    ink = '#1F1A2E'
    eyes = {
        'cool': f'<rect x="-62" y="-118" width="54" height="34" rx="10" fill="{ink}"/><rect x="8" y="-118" width="54" height="34" rx="10" fill="{ink}"/><rect x="-10" y="-108" width="20" height="7" fill="{ink}"/><rect x="-52" y="-112" width="20" height="6" rx="3" fill="#fff" opacity=".35"/><rect x="18" y="-112" width="20" height="6" rx="3" fill="#fff" opacity=".35"/>',
        'happy': f'<path d="M-50 -98 q14 -16 28 0 M22 -98 q14 -16 28 0" stroke="{ink}" stroke-width="9" fill="none" stroke-linecap="round"/>',
        'think': f'<circle cx="-34" cy="-100" r="10" fill="{ink}"/><circle cx="34" cy="-100" r="10" fill="{ink}"/>',
    }.get(mood, '')
    mouth = f'<path d="M-36 -40 q36 30 72 0" stroke="{ink}" stroke-width="10" fill="none" stroke-linecap="round"/>' if mood != 'think' else f'<path d="M-20 -36 h40" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>'
    return f'''<g transform="translate({x} {y+40*s}) scale({s*1.3})">
<rect x="-5" y="-270" width="10" height="60" rx="5" fill="#B9A8FF"/><rect x="-5" y="60" width="10" height="110" rx="5" fill="#B9A8FF"/>
<path d="M-75 0 L-110 50" stroke="#8A6CFF" stroke-width="18" stroke-linecap="round"/>
<path d="M75 -60 L100 -94" stroke="#8A6CFF" stroke-width="18" stroke-linecap="round"/><circle cx="104" cy="-98" r="14" fill="#8A6CFF"/>
<rect x="-75" y="-220" width="150" height="250" rx="34" fill="url(#cg)"/>
<rect x="-58" y="-200" width="24" height="190" rx="12" fill="#fff" opacity=".18"/>
{eyes}{mouth}</g>'''
