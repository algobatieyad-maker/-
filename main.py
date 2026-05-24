import modal
import os

# تعريف تطبيق مودال
app = modal.App("hermes-agent")

# إعداد بيئة التشغيل مع مكتبة groq
image = modal.Image.debian_slim().pip_install("groq")

# الوظيفة التي ستتصل بذكاء Groq
@app.function(image=image, secrets=[modal.Secret.from_name("hermes-keys")])
def analyze_business_idea(idea):
    from groq import Groq
    client = Groq(api_key=os.environ["GROQ_API_KEY"])
    
    completion = client.chat.completions.create(
        model="llama3-70b-8192",
        messages=[
            {"role": "system", "content": "أنت مساعد خبير في تبسيط الذكاء الاصطناعي للبزنس."},
            {"role": "user", "content": f"بسط لي هذه الفكرة للبزنس: {idea}"}
        ],
    )
    return completion.choices[0].message.content

@app.local_entrypoint()
def main(idea: str = "كيف أستخدم الذكاء الاصطناعي في متجري؟"):
    print(analyze_business_idea.remote(idea))
