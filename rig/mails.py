# mails.py <newsletter.html> <mails.json>: the two test mails, one per picture size and one published newsletter
import json, re, sys
pic = 'https://raw.githubusercontent.com/dreamshiftdev/dreamshift/master/assets/social-preview.png'
cases = [('A1 width=600 height=""', 'width="600" height=""'), ('A2 width="" height=60', 'width="" height="60"'),
         ('A3 width="" height=""', 'width="" height=""'), ('A4 height with one space', 'width="300" height=" "'),
         ('B1 600 x 100, both set', 'width="600" height="100"'), ('B2 no size at all', ''), ('B3 width=100%', 'width="100%" height="auto"'),
         ('C1 1 x 1 pixel', 'width="1" height="1"'), ('C2 height=0', 'width="600" height="0"'), ('C3 style width:1px', 'style="width:1px;height:1px"'),
         ('C4 display:none, empty height', 'width="600" height="" style="display:none"')]
html = '<div>' + ''.join(f'<p>{t}</p><img id="{t[:2]}" src="{pic}" {a} alt="{t[:2]}">' for t, a in cases) + '</div>'
mail = lambda subject, body: {'subject': subject, 'from': 'Newsletter <news@example.com>', 'html': body}
json.dump({'cases': mail('Picture sizes', html), 'news': mail('Published newsletter, November 2023', open(sys.argv[1], errors='replace').read())}, open(sys.argv[2], 'w'))
