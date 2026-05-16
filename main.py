from config import GEMINI_API_KEY
import os,re,time
from PIL import Image
import google.generativeai as genai
from colorama import init,Fore

init(autoreset=True)
genai.configure(api_key = GEMINI_API_KEY)
MODEL_NAME = "models/gemini-flash-latest"

