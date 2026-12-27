from time import sleep
from requests import get, post, put
from random import randint
class Tube:
	def __init__(self, authToken):
		self.authToken = authToken
		self.token = None
		self.youtube_api_key = None
		self.host = "http://mutupipe.westus2.cloudapp.azure.com:3000"
		self.signIn()
		self.getMember()
	def signIn(self):
		url = self.host + "/api/signIn"
		headers = {
			"token": self.authToken,
			"versionCode": "192",
			"android": "35",
			"device": "Xiaomi "+str(randint(11111,99999))+"RAD8C",
			"locale": "VN",
			"deviceToken": "cC-RMBm8QtSh4pBaix0T7G:APA"+str(randint(11,99))+"bEl5LfUQ27Y2_dZFGZHltEgYL2ZVSEhzvQLnsqjyQrHdeCRW_0Qz4JbIr4kdptOESmQ9BJN"+str(randint(1,9))+"Afm0fuZxV7R4LAkzBkNXsA4nNCh1OujwuzTWx5Ke6k",
			"User-Agent": "okhttp/3.12.0"
		}

		while True:
			try:
				response = post(url, headers = headers).json()
			except:
				continue
			if response["retCode"] == 0:
				self.token = response["result"]["token"]
				self.youtube_api_key = response["result"]["youtube_api_key"]
				return True
			else:
				print (response)
				continue
	def getMember (self):
		url = self.host + "/api/member"
		headers = {
			"token": self.token,
			"Host": "mutupipe.westus2.cloudapp.azure.com:3000",
			"Connection": "Keep-Alive",
			"Accept-Encoding": "gzip",
			"User-Agent": "okhttp/3.12.0"
		}

		while True:
			try:
				response = get(url, headers = headers).json()
			except:
				continue
			if response["retCode"] == 0:
				self.coin = response["result"]["coin"]
				self.email = response["result"]["email"]
				return True
			else:
				print (response)
				continue

	def getJob(self):
		url = self.host + "/api/video"
		headers = {
			"token": self.token,
			"Host": "mutupipe.westus2.cloudapp.azure.com:3000",
			"Connection": "Keep-Alive",
			"Accept-Encoding": "gzip",
			"User-Agent": "okhttp/3.12.0"
		}

		while True:
			try:
				response = get(url, headers = headers).json()
			except:
				continue
			if response["retCode"] == 0:
				self.videoId = response["result"]["videoId"]
				self.playSecond = response["result"]["playSecond"]
				return True
			else:
				print (response)
				continue

	def complete(self):
		url = self.host + "/api/video"
		headers = {
			"token": self.token,
			"Host": "mutupipe.westus2.cloudapp.azure.com:3000",
			"Connection": "Keep-Alive",
			"Accept-Encoding": "gzip",
			"User-Agent": "okhttp/3.12.0"
		}
		body = {
			"id": self.videoId,
			"playCount": 0,
			"playSecond": 0,
			"boost": 0,
			"status": ""
		}

		while True:
			try:
				response = put (url, headers = headers, json = body).json()
			except:
				continue
			if response["retCode"] == 0:
				coin = response["result"]["coin"]
				self.earn = int(coin) - int(self.coin)
				self.coin = coin
				return True
			else:
				print (response)
				continue

