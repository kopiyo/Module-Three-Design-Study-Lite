from playwright.sync_api import sync_playwright
import sys
shots=[('food_access_tool_v1.html','v1_default.png',[]),
 ('food_access_tool_v1.html','v1_mississippi.png',["selectState('Mississippi')"]),
 ('food_access_tool_v1.html','v1_map_vehicle.png',["setMeasure('veh')","selectState('Ohio')"]),
 ('food_access_tool_v2.html','v2_us.png',[]),
 ('food_access_tool_v2.html','v2_us_10mi.png',["setBand(2)"]),
 ('food_access_tool_v2.html','v2_newmexico_10mi.png',["setBand(2)","selectState('New Mexico')","focusOn(D.n.findIndex((n,i)=>n==='McKinley County'&&D.s[i]==='New Mexico'))"]),
]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':700})
    errs=[]; pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None); pg.on('pageerror',lambda e: errs.append(str(e)))
    for f,o,acts in shots:
        pg.goto('file:///home/claude/work/'+f); pg.wait_for_timeout(800)
        for a in acts: pg.evaluate(a); pg.wait_for_timeout(300)
        pg.wait_for_timeout(600); pg.screenshot(path=o,full_page=True)
    print('errors',errs)
    b.close()
