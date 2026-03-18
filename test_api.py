#!/usr/bin/env python3
"""
Quick test to see if Google Gemini API is accessible
"""
import os
import time
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv('GOOGLE_API_KEY')

if not api_key:
    print("❌ No API key found!")
    exit(1)

print("✅ API Key found")
print("🧪 Testing Google Gemini API connection...\n")

try:
    # Test 1: Direct API call
    print("Test 1: Direct google-generativeai...")
    import google.generativeai as genai
    
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-flash')
    
    start = time.time()
    response = model.generate_content("Say 'Hello' in 1 word")
    elapsed = time.time() - start
    
    print(f"✅ Response: {response.text}")
    print(f"⚡ Time: {elapsed:.2f}s\n")
    
except Exception as e:
    print(f"❌ Direct API failed: {e}\n")

try:
    # Test 2: LangChain call
    print("Test 2: LangChain + Gemini...")
    from langchain_google_genai import ChatGoogleGenerativeAI
    from langchain.prompts import PromptTemplate
    from langchain.chains import LLMChain
    
    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-flash",
        google_api_key=api_key,
        temperature=0.7,
        timeout=30
    )
    
    prompt = PromptTemplate(
        input_variables=["word"],
        template="Say '{word}' in 1 word"
    )
    
    chain = LLMChain(llm=llm, prompt=prompt)
    
    start = time.time()
    result = chain.run(word="Hello")
    elapsed = time.time() - start
    
    print(f"✅ Response: {result}")
    print(f"⚡ Time: {elapsed:.2f}s\n")
    
except Exception as e:
    print(f"❌ LangChain failed: {e}\n")

print("\n" + "="*50)
print("If both tests passed quickly (<5s each), the app should work fine.")
print("If they're slow or fail, there might be a network/proxy issue.")
print("="*50)
