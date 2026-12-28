"""English lines on the Floor page and their AI translations (not reviewed by native readers).
Each EN row is (key, exact English fragment, how to write the translation back)."""
import pathlib, re
rows=[]
def h(k,en,tpl='§'):  # text inside the page
    rows.append((k, tpl.replace('§',en), tpl))
def j(k,old,exprs): rows.append((k,old,exprs))
h('title','MVL Floor Check','<title>§</title>')
h('ogtitle','MVL Floor Check','title" content="§">')
h('h1','MVL Floor Check','<h1>§</h1>')
h('desc','A small weekly health routine and small ways to help around you.')
h('imgalt','EarthFixer. Got two minutes? Fix one small thing.')
h('back','Back to EarthFixer','<a href="../">§</a>')
h('lede','A small weekly routine for staying strong, active and connected as you age. Each part has some human evidence behind it; the routine as a whole has not been tested. It needs no special kit, and a beginner can start this week. Tap each part as you do it. Each one lights up in its own colour when you have met it.')
h('notice','<strong>General information, not health, medical or legal advice.</strong> You must talk to a doctor before you change your health or lifestyle routine, including starting anything on this page.','<p class="notice">§</p>')
h('before','Before you start','>§</h2>')
h('g1','I understand this is general information, not health, medical or legal advice.','<span>§</span>')
h('g2','I will talk to a doctor before changing my health or lifestyle routine.','<span>§</span>')
h('accept','Accept and continue','>§</button>')
h('local','Your acceptance is saved in this browser only. Nothing is sent to us.')
h('banner0','0 of 4 parts done this week','>§</div>')
h('thisweek','This week','>§</h2>')
h('weeks','Weeks','aria-label="§"')
for k,en in [('slow','Slow'),('warm','Warm'),('strong','Strong'),('together','Together')]:
    h(k,en,'<h3>§</h3>'); 
h('mod','Moderate','<span class="trust">§</span>')
h('modweak','Moderate to weak','<span class="trust">§</span>')
h('opinion','Opinion','<span class="trust">§</span>')
h('slowhow','Wall hold. Back to a wall, slide down until your knees bend, hold 2 minutes, rest 1. Four holds a day, three days a week. About 35 min.')
h('slowsafe','<strong>Safety:</strong> Breathe normally all the way through and never hold your breath. Go only as low as is comfortable, and start with shorter holds if two minutes is too much. Stop if your knees hurt, you feel dizzy, your heart races, you get chest pain or your breathing becomes laboured. Call 999 if you have chest pain that is sudden, or feels tight or like squeezing, pressure, burning or indigestion; if pain spreads to your left or right arm, or your neck, jaw, stomach or back; if you have chest pain and feel sweaty, sick, light-headed or short of breath; if you are struggling to breathe; if your lips or skin turn pale, blue or grey; or if someone passes out. See your GP first if your blood pressure is very high or not yet controlled, or you have a heart condition.')
for n in (1,2,3): h(f'day{n}',f'Day {n}','>§</button>')
h('holdlen','Hold length','>§</label>')
h('s30','30 seconds','>§</option>'); h('m1','1 minute','>§</option>'); h('m2','2 minutes','>§</option>')
h('tstart','Start wall-hold timer','>§</button>')
h('pause','Pause','id="tPause">§</button>')
h('stop','Stop','id="tStop">§</button>')
h('ticknext','Tick next day','>§</button>')
h('timersafe','Ask a doctor before your first hold. Breathe normally all the way through and never hold your breath. Go only as low as is comfortable, and stop if your knees hurt. If two minutes is too much, start with shorter holds. Stop if you feel dizzy, your heart races, you get chest pain or your breathing becomes laboured. Call 999 if you have chest pain that is sudden, or feels tight or like squeezing, pressure, burning or indigestion; if pain spreads to your left or right arm, or your neck, jaw, stomach or back; if you have chest pain and feel sweaty, sick, light-headed or short of breath; if you are struggling to breathe; if your lips or skin turn pale, blue or grey; or if someone passes out.')
h('warmhow','Brisk walking or cycling that leaves you warm and slightly breathless. 75 minutes a week: about 11 minutes every day, or 15 minutes on five days. On top of that, break up long spells of sitting with a few minutes on your feet.')
h('minutes','Minutes','>§</label>')
h('minus','Take off 5 minutes','aria-label="§"')
h('stronghow','Two bodyweight sessions you will repeat: squats to a chair, wall or knee press-ups, lunges, step-ups. 30 minutes in all. From 65, include balance moves in these sessions, as UK guidance asks. If you have fallen in the past year or feel unsteady, hold a chair or wall for every move, or start with a supervised class.')
h('ses1','Session 1','>§</button>'); h('ses2','Session 2','>§</button>')
h('togetherhow','The same people, the same activity, every week, for at least eight weeks. About 60 minutes. Choose a free or low-cost group, such as a walking group.')
h('went','I went to my group','>§</button>')
h('eat','Eat','<h3>§</h3>')
h('eatnote','Left empty on purpose. On the author\'s reading, no food habit passed all four tests.')
h('tests','An item is on the Floor only if it passes four tests: human evidence on a real outcome or a validated marker; no kit and close to free; a beginner can start this week; and small enough to fit the total.')
h('howmuch','How much time is it?','>§</h2>')
h('minweek','min a week','<small>§</small>')
h('hm0','About 3 h 20 min','>§</p>')
h('ticks','Your ticks and where they live','>§</h2>')
h('tickstext','Your ticks are saved in this browser on this device, so they survive closing the tab and restarting. They are lost if you clear site data, use a private window, or switch browser or device. Some browsers may also clear a site you have not visited for a while. Nothing is sent anywhere, so nobody else can restore them for you.')
h('keep','To keep a copy or move to another device: make a backup code, paste it somewhere safe (a note to yourself), and paste it back here to restore.')
h('bk','Backup code','>§</label>')
h('bkmake','Make backup code','>§</button>')
h('copy','Copy','id="bkCopy">§</button>')
h('restore','Restore from code','>§</button>')
h('clear','Clear all ticks','id="reset">§</button>')
h('care1','Wall holds raise your blood pressure while you hold, so breathe normally all the way through and never hold your breath. See your GP first if yours is very high or not yet controlled, or you have a heart condition.')
h('care2','If you live with a condition that flares, swap rather than stop: gentle range-of-motion work in place of anything vigorous on an inflamed joint. Ask your clinician what "swap" should mean for you.')
h('care3','From 65, UK guidance adds balance and flexibility work on at least 2 days a week. A Cochrane review of people aged 60 and over living at home found that balance and functional exercise cut the rate of falls by about a quarter (39 studies, 7,920 people, high certainty). The review as a whole covered 108 trials. Its searches ran to May 2018. This page does not teach balance work, so if you can, join a qualified strength and balance class.')
h('care4','The Floor covers movement, food and company. It does not cover sleep, smoking, alcohol or medical screening. They matter and sit outside this page.')
h('care5','This is general information, not health, medical or legal advice. Talk to a doctor before changing your health or lifestyle routine. Meeting the Floor is not a health score.','<li>§</li>')
h('sure','How sure is it?','>§</h2>')
for k,en in [('slow','Slow'),('warm','Warm'),('strong','Strong'),('together','Together'),('eat','Eat')]:
    rows.append((k if k!='eat' else 'eat', f'<th>{en}</th>', '<th>§</th>'))
h('gslow',"Moderate (the author's grade; the review did not rate certainty). Pooled randomised trials found isometric training lowered resting blood pressure, which is a marker, not a health outcome, and only 4 of the 24 isometric results in the review came from wall squats. The 2-minute holds match the trials; the shorter options in the timer are an easier start and are not what was tested. The depth is left to you and may be shallower, and this gentler version has not been tested.")
h('gwarm','Moderate for the 75 minutes: large observational studies link regular moderate activity with a lower risk of early death, but people who already move more may simply be healthier. Spreading it out and breaking up sitting follow the UK guidance. Weak for walking breaks: one six-week trial in 30 adults aged 18 to 45 with overweight or obesity and no chronic disease split 45 minutes of daily brisk walking, five days a week (three times the Floor\'s amount), into five-minute walks about every hour. That improved some blood-sugar measures more than one long walk, with no change in insulin sensitivity, and on time in range the one-walk group got worse. The trial had no group that did no walking.')
h('gstrong','Moderate to weak. UK guidance asks for muscle strengthening on at least 2 days a week. A 2022 review of 16 cohort studies linked muscle strengthening with a lower risk of early death and major disease, strongest at about 30 to 60 minutes a week; it cannot show cause, and its authors rated their evidence very low for most outcomes.')
h('gtog',"Moderate to weak. Observational studies link strong social ties with longer survival. That is a link, not proof of cause. The eight weeks and keeping to the same group are the author's design and have not been tested.")
h('geat','Opinion.','<td>§</td>')
h('total',"The tests and the total are the author's design, and nobody has trialled this package. UK guidance (Chief Medical Officers, refreshed 10 July 2026) asks adults 19 to 64 for at least 150 minutes of moderate or 75 of vigorous activity a week, plus strengthening on at least 2 days, activity every day and less time sitting. From 65 it adds balance and flexibility work. The Floor's 200 minutes include 75 aerobic, so it is below that target on purpose. Treat it as a place to start.")
h('grades',"The grades are the author's own judgement.")
h('sources','See the sources','>§</a>')
h('by','Minimum Viable Longevity by Gareth Wong, EarthFixer. Floor Check, 27 December 2026. Review: October 2027.')
h('disc','General information, not health, medical or legal advice. Talk to a doctor first.','<strong>§</strong></p>')
h('free','Free to use. This page sells nothing, asks for nothing, and sends nothing anywhere. The company hosting it may log technical data such as your IP address.')
h('who',"Gareth Wong is not a clinician. His household works on other ideas about social activity and wellbeing, so has an interest in people joining groups. He also makes a fermented chilli oil, which isn't on sale.")
h('nhs1','NHS heart attack advice','>§</a>')
h('nhs2','NHS chest pain advice','>§</a>')
# script
h('done','Done','return "§";')
j('s_slow','return w.slow.filter(Boolean).length + " of 3 days";',{'n':'w.slow.filter(Boolean).length'})
j('s_strong','return w.strong.filter(Boolean).length + " of 2 sessions";',{'n':'w.strong.filter(Boolean).length'})
j('s_warm','return w.warm + " of " + TARGET + " min, " + (TARGET - w.warm) + " to go";',{'n':'w.warm','t':'TARGET','left':'(TARGET - w.warm)'})
h('notyet','Not yet this week','return "§";')
j('tab','\'<span class="wk">Week \' + (i + 1) + \' (\' + count(w) + \' of 4)</span>',{'w':'(i + 1)','n':'count(w)'})
h('allmet','Floor met this week','all ? "§" :')
j('banner',' n + " of 4 parts done this week";',{'n':'n'})
j('weeksum','full + " of 4 weeks complete. A week counts when all four parts are done.";',{'n':'full'})
h('hm','About 3 h 20 min','$("calcHm").textContent = "§";')
h('calcnote','Slow 35 + Warm 75 + Strong 30 + Together 60. The group hour is counted on its own, even if it is active, so your warm minutes stay spread over most days.')
h('bkmade','Backup code made. Copy it and keep it somewhere safe.')
h('bkfirst','Make a backup code first.')
h('copied','Copied.','msg("§");')
h('selcopy','Select and copy the code above.')
h('badcode','That code did not look right. Paste a whole backup code into the box and try again.')
h('again','Click again to clear every tick')
h('clear2','Clear all ticks','b.textContent = "§"; }')
h('restored','Restored.')
h('cleared','Cleared.')
h('getwall','Get to the wall')
j('hold','n: "Hold " + (pi + 1) + " of 4",',{'n':'(pi + 1)'})
h('rest','Rest','"§"')
h('resume','Resume','"§"')
h('pause2','Pause','$("tPause").textContent = "§"')
h('complete','Done. Four holds complete.')
EN = rows
LANGS = ['es', 'fr', 'de', 'ja', 'zh-cn', 'zh-hk', 'zh-tw']

# The emergency wording is taken from each language's Floor Week page, so the two pages never disagree.
_START = {'es': 'Para si te mareas', 'fr': 'Arrêtez si vous', 'de': 'Hören Sie auf, wenn', 'ja': 'めまい、動悸',
          'zh-cn': '如果头晕', 'zh-hk': '如感到頭暈', 'zh-tw': '如果頭暈'}

def _emergency(lang):
    page = (pathlib.Path(__file__).resolve().parent.parent / 'week' / lang / 'index.html').read_text(encoding='utf-8')
    return re.search(re.escape(_START[lang]) + r'.*?(?=</p>)', page, re.S).group(0)

def _load():
    out = {}
    for lang in LANGS:
        d = {}
        for block in (pathlib.Path(__file__).parent / 'floor_i18n' / (lang + '.txt')).read_text(encoding='utf-8').splitlines():
            if block.strip():
                k, v = block.split('\t', 1) if '\t' in block else block.split(' | ', 1)
                d[k] = v.replace('{EMERGENCY}', _emergency(lang))
        d.setdefault('clear2', d['clear'])
        d.setdefault('pause2', d['pause'])
        out[lang] = d
    return out

TEXT = _load()
