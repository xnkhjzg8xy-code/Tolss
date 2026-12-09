from TikSign import sign, Newparams, xtoken, trace_id, xor, host, UserAgentTik
import requests,os,random
import time
os.system('pip install TikSign')
id = input("Enter ID : ")
tok = input("Enter Token : ")
os.system("clear")

def get_working_host():
    working_hosts = [
        "api16-normal-c-alisg.tiktokv.com",
        "api16-normal-useast5.tiktokv.us",
        "api19-normal-c-alisg.tiktokv.com",
        "api16-normal.tiktokv.com",
        "api22-normal-c-alisg.tiktokv.com"
    ]
    return random.choice(working_hosts)

def c():
	while True:
		try:
			user= "".join(random.choice('1234567890qwertyuiopasdfghjklzxcvbnm')for i in range(4))
			params = {
			  'id': user,
			  'device_platform': "android",
			  'os': "android",
			  'ssmix': "a",
			  '_rticket': str(int(time.time() * 1000)),
			  'cdid': "b896aa45-f488-486c-8dcf-ede8deffac67",
			  'channel': "googleplay",
			  'aid': "1233",
			  'app_name': "musical_ly",
			  'version_code': "370104",
			  'version_name': "37.1.4",
			  'manifest_version_code': "2023701040",
			  'update_version_code': "2023701040",
			  'ab_version': "37.1.4",
			  'resolution': "1080*2220",
			  'dpi': "440",
			  'device_type': "Redmi Note 8 Pro",
			  'device_brand': "Redmi",
			  'language': "ar",
			  'os_api': "30",
			  'os_version': "11",
			  'ac': "mobile",
			  'is_pad': "0",
			  'current_region': "YE",
			  'app_type': "normal",
			  'sys_region': "EG",
			  'last_install_time': "1730471473",
			  'mcc_mnc': "42103",
			  'timezone_name': "Asia/Aden",
			  'residence': "YE",
			  'app_language': "ar",
			  'carrier_region': "YE",
			  'timezone_offset': "10800",
			  'host_abi': "arm64-v8a",
			  'locale': "ar",
			  'ac2': "lte",
			  'uoo': "0",
			  'op_region': "YE",
			  'build_number': "37.1.4",
			  'region': "EG",
			  'ts': str(int(time.time())),
			  'iid': "7431813370280691461",
			  'device_id': "7426861124518282753",
			  'openudid': "70301baa15f90dc8"
			}
			
			params.update(Newparams())
			
			ua = UserAgentTik(params)
			params.update({'device_type': ua["type"]})
			params.update({'device_brand': ua["brand"]})
			
			signature = sign(params=params, payload=None, cookie=None, version="8404")
			
			trace = trace_id()
			
			headers = {
			  'User-Agent': ua["User-Agent"],
			  'x-tt-pba-enable': "1",
			  'sdk-version': "2",
			  'x-tt-dm-status': "login=0;ct=1;rt=7",
			  'passport-sdk-version': "6031490",
			  'oec-vc-sdk-version': "3.0.4.i18n",
			  'x-vc-bdturing-sdk-version': "2.3.8.i18n",
			  'x-tt-store-region': "ye",
			  'x-tt-store-region-src': "did",
			  'rpc-persist-pyxis-policy-v-tnc': "1",
			  'x-ss-dp': "1233",
			  'x-tt-trace-id': trace,
			}
			 
			headers.update(signature)
			
			api = get_working_host()
			
			try:
				response = requests.get(f"https://{api}/aweme/v1/user/uniqueid/", params=params, headers=headers, timeout=10)
				
				if "Unique ID is invalid" in response.text:
					use=f"""
		UserName TikTok | Good
		════════════════════
		user : {user}
		════════════════════
		By : @DEV_RAVEN 
		"""
					print(use)
					try:
						requests.post(f"https://api.telegram.org/bot{tok}/sendMessage?chat_id={id}&text="+str(use), timeout=5)
					except:
						pass
				elif "uid" in response.text:
					print(f"[ # ] - Bad : {user}")
		
			except requests.exceptions.ConnectionError:
				print(f"Connection failed for host: {api}, retrying with different host...")
				continue
			except requests.exceptions.Timeout:
				print(f"Timeout for host: {api}, retrying...")
				continue
			except Exception as e:
				print(f"Request error: {e}, retrying...")
				continue
				
		except Exception as e:
			print(f"General error: {e}, continuing...")
			continue

import threading
threads = []
for i in range(6):
	t = threading.Thread(target=c)
	threads.append(t)
	t.start()
for t in threads:
	t.join()
