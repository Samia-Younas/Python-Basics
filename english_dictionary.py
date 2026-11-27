English_Dictionary={
    "Exhausted": "تھکا ہوا / نڈھال",
    "Abundant": "وافر / کثیر",
    "Accurate": "درست / صحیح",
    "Achieve": "حاصل کرنا / کامیاب ہونا",
    "Admire": "تعریف کرنا / سراہنا",
    "Ambition": "مقصد / آرزو",
    "Ancient": "قدیم / پرانا",
    "Anxiety": "بے چینی / پریشانی",
    "Appreciate": "قدر کرنا / سراہنا",
    "Brave": "بہادر / دلیر",
    "Brilliant": "شاندار / ذہین",
    "Calm": "پرسکون / خاموش",
    "Challenge": "چیلنج / للکار",
    "Compassion": "ہمدردی / رحم دلی",
    "Confidence": "اعتماد / بھروسہ",
    "Courage": "ہمت / حوصلہ",
    "Curious": "متجسس / جاننے کا شوقین",
    "Determine": "طے کرنا / پختہ ارادہ کرنا",
    "Diligent": "محنتی / جفاکش",
    "Disaster": "آفت / تباہی",
    "Eloquent": "خوش بیان / فصیح",
    "Empathy": "احساس / ہمدردی",
    "Encourage": "حوصلہ افزائی کرنا",
    "Enormous": "بہت بڑا / دیو ہیکل",
    "Essential": "ضروری / لازمی",
    "Flexible": "لچکدار",
    "Fragile": "نازک / کمزور",
    "Generous": "سخی / فیاض",
    "Gratitude": "شکر گزاری / احسان مندی",
    "Harmony": "ہم آہنگی / اتفاق",
    "Hesitate": "ہچکچانا",
    "Honest": "ایماندار / سچا",
    "Humble": "عاجز / منکسر المزاج",
    "Illuminate": "روشن کرنا / اجاگر کرنا",
    "Immense": "بے پناہ / وسیع",
    "Inevitable": "ناگزیر / اٹل",
    "Innocent": "معصوم / بے گناہ",
    "Inspire": "متاثر کرنا / ترغیب دینا",
    "Knowledge": "علم / واقفیت",
    "Loyal": "وفادار",
    "Magnificent": "شاندار / عظیم الشان",
    "Mysterious": "پراسرار",
    "Neglect": "غفلت برتنا / نظر انداز کرنا",
    "Obstacle": "رکاوٹ",
    "Optimistic": "پرامید",
    "Patience": "صبر / تحمل",
    "Perseverance": "ثابت قدمی / استقامت",
    "Reliable": "قابلِ اعتماد",
    "Sincere": "مخلص",
    "Wisdom": "حکمت / دانائی"
}
word=input("Whose word meaning you want to find out? ").lower()
for key,value in English_Dictionary.items():
    key=key.lower()
    if key==word:
        print(key,value)
        break
else:
    print("word not found")









    
    




