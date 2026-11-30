import asyncio, aiohttp, os, sys, json, re, uuid, binascii, random, time, urllib.parse
from collections import deque

try:
    from SignerPy import sign as SS, get
    from MedoSigner import Argus, Gorgon, Ladon, md5
except:
    os.system("pip install --upgrade pip")
    os.system("pip install SignerPy==0.12.0 MedoSigner")
    from SignerPy import sign as SS, get
    from MedoSigner import Argus, Gorgon, Ladon, md5

tk = input("token  : ")
ci = input("id : ")

ct = {
    "SA": {"c": "SA", "k": ["سعودي", "الرياض", "جدة", "ksa", "saudi", "riyadh", "jeddah"], "a": "السعودية", "e": "Saudi Arabia"},
    "AE": {"c": "AE", "k": ["اماراتي", "دبي", "ابوظبي", "uae", "dubai", "emirates"], "a": "الإمارات", "e": "UAE"},
    "EG": {"c": "EG", "k": ["مصري", "القاهرة", "egypt", "cairo", "مصر"], "a": "مصر", "e": "Egypt"},
    "IQ": {"c": "IQ", "k": ["عراقي", "بغداد", "iraq", "baghdad", "العراق"], "a": "العراق", "e": "Iraq"},
    "JO": {"c": "JO", "k": ["اردني", "عمان", "jordan", "amman", "الاردن"], "a": "الأردن", "e": "Jordan"},
    "KW": {"c": "KW", "k": ["كويتي", "kuwait", "الكويت"], "a": "الكويت", "e": "Kuwait"},
    "BH": {"c": "BH", "k": ["بحريني", "bahrain", "البحرين"], "a": "البحرين", "e": "Bahrain"},
    "QA": {"c": "QA", "k": ["قطري", "qatar", "الدوحة", "قطر"], "a": "قطر", "e": "Qatar"},
    "OM": {"c": "OM", "k": ["عماني", "oman", "مسقط", "عمان"], "a": "عمان", "e": "Oman"},
    "LB": {"c": "LB", "k": ["لبناني", "بيروت", "lebanon", "beirut"], "a": "لبنان", "e": "Lebanon"},
    "SY": {"c": "SY", "k": ["سوري", "دمشق", "syria", "damascus"], "a": "سوريا", "e": "Syria"},
    "PS": {"c": "PS", "k": ["فلسطيني", "غزة", "palestine", "gaza"], "a": "فلسطين", "e": "Palestine"},
    "YE": {"c": "YE", "k": ["يمني", "صنعاء", "yemen", "sanaa"], "a": "اليمن", "e": "Yemen"},
    "LY": {"c": "LY", "k": ["ليبي", "طرابلس", "libya", "tripoli"], "a": "ليبيا", "e": "Libya"},
    "TN": {"c": "TN", "k": ["تونسي", "تونس", "tunisia", "tunis"], "a": "تونس", "e": "Tunisia"},
    "DZ": {"c": "DZ", "k": ["جزائري", "الجزائر", "algeria", "algiers"], "a": "الجزائر", "e": "Algeria"},
    "MA": {"c": "MA", "k": ["مغربي", "الرباط", "morocco", "rabat"], "a": "المغرب", "e": "Morocco"},
    "SD": {"c": "SD", "k": ["سوداني", "الخرطوم", "sudan", "khartoum"], "a": "السودان", "e": "Sudan"},
    "TR": {"c": "TR", "k": ["تركي", "اسطنبول", "turkey", "istanbul", "ankara"], "a": "تركيا", "e": "Turkey"},
    "US": {"c": "US", "k": ["امريكي", "usa", "america", "newyork", "california"], "a": "أمريكا", "e": "USA"},
    "GB": {"c": "GB", "k": ["بريطاني", "لندن", "uk", "london", "england"], "a": "بريطانيا", "e": "UK"},
    "DE": {"c": "DE", "k": ["الماني", "برلين", "germany", "berlin"], "a": "ألمانيا", "e": "Germany"},
    "FR": {"c": "FR", "k": ["فرنسي", "باريس", "france", "paris"], "a": "فرنسا", "e": "France"},
    "IT": {"c": "IT", "k": ["ايطالي", "روما", "italy", "rome", "milano"], "a": "إيطاليا", "e": "Italy"},
    "ES": {"c": "ES", "k": ["اسباني", "مدريد", "spain", "madrid", "barcelona"], "a": "إسبانيا", "e": "Spain"},
    "NL": {"c": "NL", "k": ["هولندي", "امستردام", "netherlands", "amsterdam"], "a": "هولندا", "e": "Netherlands"},
    "BE": {"c": "BE", "k": ["بلجيكي", "بروكسل", "belgium", "brussels"], "a": "بلجيكا", "e": "Belgium"},
    "SE": {"c": "SE", "k": ["سويدي", "ستوكهولم", "sweden", "stockholm"], "a": "السويد", "e": "Sweden"},
    "NO": {"c": "NO", "k": ["نرويجي", "اوسلو", "norway", "oslo"], "a": "النرويج", "e": "Norway"},
    "DK": {"c": "DK", "k": ["دنماركي", "كوبنهاجن", "denmark", "copenhagen"], "a": "الدنمارك", "e": "Denmark"},
    "FI": {"c": "FI", "k": ["فنلندي", "هلسنكي", "finland", "helsinki"], "a": "فنلندا", "e": "Finland"},
    "PL": {"c": "PL", "k": ["بولندي", "وارسو", "poland", "warsaw"], "a": "بولندا", "e": "Poland"},
    "AT": {"c": "AT", "k": ["نمساوي", "فيينا", "austria", "vienna"], "a": "النمسا", "e": "Austria"},
    "CH": {"c": "CH", "k": ["سويسري", "زيورخ", "switzerland", "zurich"], "a": "سويسرا", "e": "Switzerland"},
    "PT": {"c": "PT", "k": ["برتغالي", "لشبونة", "portugal", "lisbon"], "a": "البرتغال", "e": "Portugal"},
    "GR": {"c": "GR", "k": ["يوناني", "اثينا", "greece", "athens"], "a": "اليونان", "e": "Greece"},
    "RU": {"c": "RU", "k": ["روسي", "موسكو", "russia", "moscow"], "a": "روسيا", "e": "Russia"},
    "UA": {"c": "UA", "k": ["اوكراني", "كييف", "ukraine", "kyiv"], "a": "أوكرانيا", "e": "Ukraine"},
    "CN": {"c": "CN", "k": ["صيني", "بكين", "china", "beijing", "shanghai"], "a": "الصين", "e": "China"},
    "JP": {"c": "JP", "k": ["ياباني", "طوكيو", "japan", "tokyo"], "a": "اليابان", "e": "Japan"},
    "KR": {"c": "KR", "k": ["كوري", "سيول", "korea", "seoul"], "a": "كوريا", "e": "South Korea"},
    "IN": {"c": "IN", "k": ["هندي", "دلهي", "india", "delhi", "mumbai"], "a": "الهند", "e": "India"},
    "PK": {"c": "PK", "k": ["باكستاني", "اسلام اباد", "pakistan", "islamabad", "karachi"], "a": "باكستان", "e": "Pakistan"},
    "BD": {"c": "BD", "k": ["بنغلاديشي", "دكا", "bangladesh", "dhaka"], "a": "بنغلاديش", "e": "Bangladesh"},
    "ID": {"c": "ID", "k": ["اندونيسي", "جاكرتا", "indonesia", "jakarta"], "a": "إندونيسيا", "e": "Indonesia"},
    "MY": {"c": "MY", "k": ["ماليزي", "كوالالمبور", "malaysia", "kualalumpur"], "a": "ماليزيا", "e": "Malaysia"},
    "TH": {"c": "TH", "k": ["تايلندي", "بانكوك", "thailand", "bangkok"], "a": "تايلاند", "e": "Thailand"},
    "VN": {"c": "VN", "k": ["فيتنامي", "هانوي", "vietnam", "hanoi"], "a": "فيتنام", "e": "Vietnam"},
    "PH": {"c": "PH", "k": ["فلبيني", "مانيلا", "philippines", "manila"], "a": "الفلبين", "e": "Philippines"},
    "SG": {"c": "SG", "k": ["سنغافوري", "singapore"], "a": "سنغافورة", "e": "Singapore"},
    "AU": {"c": "AU", "k": ["استرالي", "سيدني", "australia", "sydney", "melbourne"], "a": "أستراليا", "e": "Australia"},
    "NZ": {"c": "NZ", "k": ["نيوزلندي", "اوكلاند", "newzealand", "auckland"], "a": "نيوزيلندا", "e": "New Zealand"},
    "CA": {"c": "CA", "k": ["كندي", "تورنتو", "canada", "toronto", "vancouver"], "a": "كندا", "e": "Canada"},
    "MX": {"c": "MX", "k": ["مكسيكي", "مكسيكو", "mexico", "mexicocity"], "a": "المكسيك", "e": "Mexico"},
    "BR": {"c": "BR", "k": ["برازيلي", "ساوباولو", "brazil", "saopaulo", "rio"], "a": "البرازيل", "e": "Brazil"},
    "AR": {"c": "AR", "k": ["ارجنتيني", "بوينس ايرس", "argentina", "buenosaires"], "a": "الأرجنتين", "e": "Argentina"},
    "CL": {"c": "CL", "k": ["تشيلي", "سانتياغو", "chile", "santiago"], "a": "تشيلي", "e": "Chile"},
    "CO": {"c": "CO", "k": ["كولومبي", "بوغوتا", "colombia", "bogota"], "a": "كولومبيا", "e": "Colombia"},
    "PE": {"c": "PE", "k": ["بيروفي", "ليما", "peru", "lima"], "a": "بيرو", "e": "Peru"},
    "VE": {"c": "VE", "k": ["فنزويلي", "كاراكاس", "venezuela", "caracas"], "a": "فنزويلا", "e": "Venezuela"},
    "ZA": {"c": "ZA", "k": ["جنوب افريقي", "جوهانسبرغ", "southafrica", "johannesburg"], "a": "جنوب أفريقيا", "e": "South Africa"},
    "NG": {"c": "NG", "k": ["نيجيري", "لاغوس", "nigeria", "lagos"], "a": "نيجيريا", "e": "Nigeria"},
    "KE": {"c": "KE", "k": ["كيني", "نيروبي", "kenya", "nairobi"], "a": "كينيا", "e": "Kenya"},
    "GH": {"c": "GH", "k": ["غاني", "اكرا", "ghana", "accra"], "a": "غانا", "e": "Ghana"},
    "IL": {"c": "IL", "k": ["اسرائيلي", "تل ابيب", "israel", "telaviv"], "a": "إسرائيل", "e": "Israel"},
    "IR": {"c": "IR", "k": ["ايراني", "طهران", "iran", "tehran"], "a": "إيران", "e": "Iran"},
    "AF": {"c": "AF", "k": ["افغاني", "كابل", "afghanistan", "kabul"], "a": "أفغانستان", "e": "Afghanistan"},
    "MR": {"c": "MR", "k": ["موريتاني", "نواكشوط", "mauritania", "nouakchott"], "a": "موريتانيا", "e": "Mauritania"},
    "SO": {"c": "SO", "k": ["صومالي", "مقديشو", "somalia", "mogadishu"], "a": "الصومال", "e": "Somalia"}
}

L = {
    "ar": {
        "sl": "اختر اللغة:\n1. العربية\n2. English\n> ",
        "cl": "الدول المتاحة:",
        "al": "هل تريد السحب من جميع الدول؟ (نعم/لا): ",
        "hc": "كم دولة تريد؟: ",
        "ec": "اكتب الدولة رقم ",
        "fr": "عدد المتابعين (مثال: 1-8): ",
        "tc": "كم حساب تريد؟: ",
        "st": "جاري البدء...",
        "dn": "تم!",
        "y": "نعم",
        "n": "لا"
    },
    "en": {
        "sl": "Select language:\n1. العربية\n2. English\n> ",
        "cl": "Available countries:",
        "al": "Pull from all countries? (yes/no): ",
        "hc": "How many countries?: ",
        "ec": "Enter country number ",
        "fr": "Followers range (ex: 1-8): ",
        "tc": "How many accounts?: ",
        "st": "Starting...",
        "dn": "Done!",
        "y": "yes",
        "n": "no"
    }
}

ln = "ar"
sc = []
mn = 0
mx = 999999999


class TH:
    def __init__(s, tc, sr, mi, ma):
        s.tc = int(tc)
        s.wp = 50
        s.ia = 20
        s.rs = set()
        s.sa = deque(maxlen=500)
        s.pu = set()
        s.rl = asyncio.Lock()
        s.sl = asyncio.Lock()
        s.fc = 0
        s.cc = 0
        s.sc = 0
        s.aw = 0
        s.s1 = 0
        s.st = time.time()
        s.sr = sr
        s.mn = mi
        s.mx = ma

    def gp(s):
        return {
            "manifest_version_code": "2023509040",
            "_rticket": str(int(time.time() * 1000)),
            "app_language": "ar",
            "app_type": "normal",
            "iid": str(random.randint(1, 10**19)),
            "channel": "googleplay",
            "device_type": "SM-G935F",
            "language": "ar",
            "host_abi": "arm64-v8a",
            "locale": "ar",
            "resolution": "576*1024",
            "openudid": str(binascii.hexlify(os.urandom(8)).decode()),
            "update_version_code": "2023509040",
            "is_pad": "0",
            "ac2": "wifi",
            "cdid": str(uuid.uuid4()),
            "sys_region": "SA",
            "os_api": "25",
            "timezone_name": "Asia/Riyadh",
            "dpi": "191",
            "carrier_region": "SA",
            "ac": "wifi",
            "device_id": str(random.randint(1, 10**19)),
            "os": "android",
            "mcc_mnc": "42001",
            "os_version": "7.1.2",
            "timezone_offset": "10800",
            "version_code": "350904",
            "app_name": "musical_ly",
            "ab_version": "35.9.4",
            "version_name": "35.9.4",
            "device_brand": "samsung",
            "op_region": "SA",
            "ssmix": "a",
            "device_platform": "android",
            "build_number": "35.9.4",
            "region": "SA",
            "aid": "1233",
            "ts": str(int(time.time()))
        }

    def gh(s):
        return {
            'Host': 'api16-normal-c-alisg.tiktokv.com',
            'Connection': 'keep-alive',
            'User-Agent': 'com.zhiliaoapp.musically/2023509040 (Linux; U; Android 7.1.2; ar_SA; SM-G935F; Build/N2G48H;tt-ok/3.12.13.4-tiktok)'
        }

    def sm(s, p, pl="", ck=""):
        ux = int(time.time())
        xs = md5(pl.encode('utf-8')).hexdigest() if pl else None
        return Gorgon(p, ux, pl, ck).get_value() | {
            "x-ladon": Ladon.encrypt(ux, 1611921764, 1233),
            "x-argus": Argus.get_sign(p, xs, ux, platform=19, aid=1233, license_id=1611921764, sec_device_id="", sdk_version="2.3.1.i18n", sdk_version_int=2)
        }

    async def sf(s, fp):
        try:
            if not ci or not os.path.exists(fp):
                return
            async with aiohttp.ClientSession() as ss:
                with open(fp, 'rb') as f:
                    d = aiohttp.FormData()
                    d.add_field('chat_id', str(ci))
                    d.add_field('document', f, filename=os.path.basename(fp))
                    await ss.post(f"https://api.telegram.org/bot{tk}/sendDocument", data=d)
        except:
            pass

    async def ss(s, sn, se):
        kw = []
        for r in s.sr:
            if r in ct:
                kw.extend(ct[r]["k"])
        if not kw:
            kw = ['a', 'b', 'c']
        
        while not se.is_set() and s.s1 < s.ia:
            try:
                kd = random.choice(kw) if random.random() < 0.5 else ''.join(random.choice('qwertyuiopasdfghjklzxcvbnm1234567890') for _ in range(random.randint(2, 5)))
                pm = s.gp()
                ul = f'https://search16-normal-c-alisg.tiktokv.com/aweme/v1/search/user/sug/?{urllib.parse.urlencode(pm)}'
                pd = {'keyword': kd, 'count': '100', 'source': 'tt_ffp_add_friends'}
                hd = s.gh()
                hd['Host'] = 'search16-normal-c-alisg.tiktokv.com'
                sg = s.sm(ul.split('?')[1], urllib.parse.urlencode(pd), "")
                hd.update(sg)
                
                async with sn.post(ul, data=pd, headers=hd, ssl=False, timeout=aiohttp.ClientTimeout(total=10)) as rp:
                    dt = await rp.json()
                
                s.sc += 1
                
                for it in dt.get("sug_list", []):
                    if s.s1 >= s.ia:
                        break
                    try:
                        ex = it.get("extra_info", {})
                        un = ex.get("sug_uniq_id", "")
                        ui = ex.get("sug_user_id", "")
                        if not un or not ui:
                            continue
                        if not re.fullmatch(r"[A-Za-z0-9_.]+", un):
                            continue
                        if ui in s.pu:
                            continue
                        s.pu.add(ui)
                        async with s.sl:
                            s.sa.append({'user_id': ui, 'username': un})
                            s.s1 += 1
                    except:
                        continue
                
                await asyncio.sleep(0.01)
            except asyncio.TimeoutError:
                continue
            except:
                await asyncio.sleep(0.05)
                continue

    async def ssa(s, sn):
        se = asyncio.Event()
        wk = 300
        
        async def mn():
            while not se.is_set():
                sys.stdout.write(f"\rseed:{s.s1}/{s.ia}|S:{s.sc}   ")
                sys.stdout.flush()
                await asyncio.sleep(0.3)
        
        mt = asyncio.create_task(mn())
        
        try:
            ts = [asyncio.create_task(s.ss(sn, se)) for _ in range(wk)]
            tm = time.time()
            while s.s1 < s.ia:
                if time.time() - tm > 60:
                    break
                await asyncio.sleep(0.5)
            se.set()
            for t in ts:
                t.cancel()
        finally:
            se.set()
            mt.cancel()
        
        sys.stdout.write("\r" + " " * 50 + "\r")
        sys.stdout.flush()

    async def ef(s, sn, ui, un):
        pt = ""
        pg = 0
        mp = 50
        
        while s.fc < s.tc and pg < mp:
            try:
                pm = s.gp()
                pm.update({"user_id": ui, "count": "100", "page_token": pt})
                pm = await asyncio.to_thread(get, params=pm)
                sg = await asyncio.to_thread(SS, params=pm, payload=None, version=4404)
                hd = s.gh()
                hd.update(sg)
                
                async with sn.get('https://api16-normal-c-alisg.tiktokv.com/lite/v2/relation/following/list/', headers=hd, params=pm, ssl=False, timeout=aiohttp.ClientTimeout(total=15)) as rp:
                    dt = await rp.json()
                
                s.cc += 1
                pg += 1
                
                for us in dt.get("followings", []):
                    if s.fc >= s.tc:
                        return
                    rg = us.get("region", "")
                    nm = us.get("unique_id", "")
                    ud = us.get("uid", "")
                    fl = us.get("follower_count", 0)
                    if rg in s.sr and nm and s.mn <= fl <= s.mx:
                        if re.fullmatch(r"[A-Za-z0-9_.]+", nm):
                            async with s.rl:
                                if nm not in s.rs:
                                    s.rs.add(nm)
                                    s.fc += 1
                                    print(f"{s.fc}/:{nm}")
                                    if ud and ud not in s.pu:
                                        s.pu.add(ud)
                                        async with s.sl:
                                            s.sa.append({'user_id': ud, 'username': nm})
                
                if not dt.get("has_more"):
                    break
                pt = dt.get("next_page_token", "")
                if not pt:
                    break
                await asyncio.sleep(0.005)
            except:
                break

    async def wk(s, sn, wi):
        s.aw += 1
        try:
            while s.fc < s.tc:
                ac = None
                async with s.sl:
                    if s.sa:
                        ac = s.sa.popleft()
                if ac:
                    await s.ef(sn, ac['user_id'], ac['username'])
                else:
                    await asyncio.sleep(0.5)
        finally:
            s.aw -= 1

    async def sp(s):
        while s.fc < s.tc:
            await asyncio.sleep(10)
            async with s.rl:
                with open("combo.txt", "w", encoding="utf-8") as f:
                    for nm in sorted(s.rs):
                        f.write(f"{nm}\n")

    async def run(s):
        try:
            open("combo.txt", "w").close()
            cn = aiohttp.TCPConnector(limit=500, limit_per_host=100, force_close=False, ssl=False)
            async with aiohttp.ClientSession(connector=cn) as sn:
                await s.ssa(sn)
                if s.s1 == 0:
                    return
                sv = asyncio.create_task(s.sp())
                mr = True
                
                async def mo():
                    while mr and s.fc < s.tc:
                        await asyncio.sleep(0.3)
                
                mt = asyncio.create_task(mo())
                nw = min(s.wp, 100)
                ws = [asyncio.create_task(s.wk(sn, i)) for i in range(nw)]
                
                while s.fc < s.tc:
                    await asyncio.sleep(0)
                    if s.aw == 0 and len(s.sa) == 0:
                        break
                
                mr = False
                sv.cancel()
                mt.cancel()
                for w in ws:
                    w.cancel()
            
            with open("combo.txt", "w", encoding="utf-8") as f:
                for nm in sorted(s.rs):
                    f.write(f"{nm}\n")
            
            if os.path.exists("combo.txt"):
                await s.sf("combo.txt")
        except:
            pass


async def gc():
    global ci
    try:
        async with aiohttp.ClientSession() as sn:
            async with sn.get(f"https://api.telegram.org/bot{tk}/getUpdates", timeout=aiohttp.ClientTimeout(total=5)) as rp:
                dt = await rp.json()
                if dt.get("result"):
                    ci = dt["result"][-1]["message"]["chat"]["id"]
                    return True
    except:
        pass
    return False


def pc():
    os.system('cls' if os.name == 'nt' else 'clear')
    cl = list(ct.keys())
    for i, c in enumerate(cl, 1):
        print(f"{i}. {ct[c]['a']} ({ct[c]['e']})")
    return cl


if __name__ == "__main__":
    os.system('cls' if os.name == 'nt' else 'clear')
    lc = input(L["ar"]["sl"]).strip()
    ln = "en" if lc == "2" else "ar"
    os.system('cls' if os.name == 'nt' else 'clear')
    asyncio.run(gc())
    print(L[ln]["cl"])
    cl = pc()
    print()
    al = input(L[ln]["al"]).strip().lower()
    
    if al in [L[ln]["y"], "نعم", "yes", "y"]:
        sc = list(ct.keys())
    else:
        hc = input(L[ln]["hc"]).strip()
        if not hc.isdigit() or int(hc) < 1:
            sys.exit()
        hc = int(hc)
        for i in range(1, hc + 1):
            ec = input(f"{L[ln]['ec']}{i}: ").strip()
            if ec.isdigit() and 1 <= int(ec) <= len(cl):
                sc.append(cl[int(ec) - 1])
    
    fr = input(L[ln]["fr"]).strip()
    if "-" in fr:
        try:
            mn, mx = fr.split("-")
            mn = int(mn.strip()) * 1000
            mx = int(mx.strip()) * 1000
        except:
            mn, mx = 0, 999999999
    else:
        mn, mx = 0, 999999999
    
    tc = input(L[ln]["tc"]).strip()
    if not tc.isdigit() or int(tc) < 1:
        sys.exit()
    
    print(L[ln]["st"])
    ht = TH(tc, sc, mn, mx)
    asyncio.run(ht.run())
