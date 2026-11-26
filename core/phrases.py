"""English -> Hindi phrase table for static screen text (titles, prompts, table headers, notes).
Applied centrally (console output, prompts, table headers) so every screen switches language with the L key.
Longest phrase wins; unknown text stays English."""

PHRASES = {
    # ---- general / status
    "Chart recalculated.": "कुंडली दोबारा गणना की गई।", "Save profiles locally? [y/N]": "प्रोफ़ाइल स्थानीय रूप से सहेजें? [y/N]",
    "Loaded saved chart (no new calculation needed).": "सहेजी कुंडली लोड की गई (नई गणना की ज़रूरत नहीं)।",
    "[R] Retry   [L] Use local engine   [any other key] Cancel": "[R] पुनः प्रयास   [L] स्थानीय इंजन   [कोई अन्य कुंजी] रद्द",
    "Thank you for using VEDIC ASTRA. Goodbye!": "वैदिक अस्त्र का उपयोग करने के लिए धन्यवाद। नमस्कार!",
    "Invalid option.": "अमान्य विकल्प।", "Select option:": "विकल्प चुनें:", "Choose": "चुनें", "Nothing to delete.": "हटाने के लिए कुछ नहीं।",
    "Generate a chart first.": "पहले कुंडली बनाएँ।", "No such profile.": "ऐसी कोई प्रोफ़ाइल नहीं।", "Press Enter to continue...": "आगे बढ़ने के लिए Enter दबाएँ...",
    "Needs the local Swiss Ephemeris engine.": "स्थानीय Swiss Ephemeris इंजन चाहिए।", "No matches.": "कोई मिलान नहीं।", "Correct!": "सही!",
    # ---- birth entry
    "☸ YOUR ENTRIES (preview) ☸": "☸ आपकी प्रविष्टियाँ (पूर्वावलोकन) ☸", "☸ BIRTH INFORMATION ☸": "☸ जन्म विवरण ☸",
    "Answer each question and press Enter. Use  <  to go back a step,  0  to exit.": "हर प्रश्न का उत्तर दें और Enter दबाएँ।  <  से पिछले चरण पर जाएँ,  0  से बाहर निकलें।  /l से भाषा बदलें।",
    "Generate My Kundli": "मेरी कुंडली बनाएँ", "Clear ONE entry": "एक प्रविष्टि हटाएँ", "Clear ALL entries": "सभी प्रविष्टियाँ हटाएँ", "Load saved profile": "सहेजी प्रोफ़ाइल लोड करें",
    "Edit that entry": "वह प्रविष्टि बदलें", "Full name": "पूरा नाम", "Date of birth (DD/MM/YYYY)": "जन्म तिथि (DD/MM/YYYY)", "Birth time (HH:MM AM/PM, or type 'unknown')": "जन्म समय (HH:MM AM/PM, या 'unknown' लिखें)",
    "Birth city (e.g. Pune, or 'Nagpur, India')": "जन्म शहर (जैसे Pune, या 'Nagpur, India')", "Name is required.": "नाम आवश्यक है।", "Date of birth is required.": "जन्म तिथि आवश्यक है।",
    "Birth time is required (type 'unknown' if you don't know it).": "जन्म समय आवश्यक है (न पता हो तो 'unknown' लिखें)।", "Birth city is required.": "जन्म शहर आवश्यक है।",
    "How accurate is this time?  [1] exact  [2] approximate (±1-2 h)  (Enter = 1)": "यह समय कितना सटीक है?  [1] सटीक  [2] अनुमानित (±1-2 घंटे)  (Enter = 1)",
    "Is this correct? [Y/n]": "क्या यह सही है? [Y/n]", "Which entry to clear? 1 name, 2 date, 3 time, 4 city": "कौन सी प्रविष्टि हटाएँ? 1 नाम, 2 तिथि, 3 समय, 4 शहर",
    "Entry cleared.": "प्रविष्टि हटाई गई।", "All entries cleared.": "सभी प्रविष्टियाँ हटाई गईं।", "Choose 1-4.": "1-4 चुनें।", "Clear ALL entries and start again? [y/N]": "सभी प्रविष्टियाँ हटाकर फिर शुरू करें? [y/N]",
    "Still needed:": "अभी भी चाहिए:", "Ready to generate": "बनाने के लिए तैयार", "Complete all four entries to continue": "आगे बढ़ने के लिए चारों प्रविष्टियाँ पूरी करें", "not entered": "दर्ज नहीं",
    "Full Name": "पूरा नाम", "Date of Birth": "जन्म तिथि", "Birth Time": "जन्म समय", "Birth City": "जन्म शहर",
    "Without a birth time the Lagna, houses and dasha timing cannot be calculated reliably. 12:00 is used only as a placeholder and house-based results will carry a warning.":
        "जन्म समय के बिना लग्न, भाव और दशा का समय विश्वसनीय रूप से नहीं निकाला जा सकता। 12:00 केवल अस्थायी मान है और भाव-आधारित फलों पर चेतावनी रहेगी।",
    # ---- tables
    "Planetary Positions (sidereal)": "ग्रह स्थिति (निरयन)", "Planet": "ग्रह", "Sign": "राशि", "Degree": "अंश", "Nakshatra": "नक्षत्र", "Status": "स्थिति", "Dignity": "बल-स्थिति",
    "Drishti→H": "दृष्टि→भाव", "Strength": "बल", "House": "भाव", "Lord": "स्वामी", "Lord in": "स्वामी स्थित", "Occupants": "उपस्थित ग्रह", "Meaning": "अर्थ", "Combust": "अस्त",
    "The 12 Houses (Whole Sign)": "12 भाव (संपूर्ण राशि पद्धति)", "Nakshatra Details": "नक्षत्र विवरण", "Body": "पिंड", "Pada": "पद", "Ruler": "स्वामी", "Degrees in sign": "राशि में अंश",
    "Vimshottari Mahadasha timeline": "विंशोत्तरी महादशा समयरेखा", "Mahadasha": "महादशा", "Start": "आरंभ", "End": "समाप्ति", "Years": "वर्ष", "Lord strength": "स्वामी बल",
    "CURRENT DASHA INFORMATION": "वर्तमान दशा की जानकारी", "PREVIOUS DASHA": "पिछली दशा", "NEXT DASHA": "अगली दशा", "Balance at birth": "जन्म पर शेष दशा", "Current": "वर्तमान", "Previous": "पिछली", "Next": "अगली",
    "Upcoming antardasha": "आगामी अंतर्दशा", "running": "चल रही", "Antardasha": "अंतर्दशा", "Pratyantardasha": "प्रत्यंतर दशा",
    "Enter a mahadasha lord (e.g. Venus) to see its antardashas, or Enter to go back": "अंतर्दशा देखने के लिए महादशा स्वामी लिखें (जैसे Venus), या वापस जाने के लिए Enter",
    "Combination": "संयोग", "Found": "मिला", "Planets": "ग्रह", "Houses": "भाव", "Yogas": "योग", "Doshas": "दोष", "None of the checked combinations are present.": "जाँचे गए कोई भी संयोग उपस्थित नहीं हैं।",
    "Current transits (Gochar)": "वर्तमान गोचर", "From Moon": "चंद्र से", "From Lagna": "लग्न से", "Effect": "प्रभाव", "Retro": "वक्री", "Sade Sati & Dhaiya through life": "जीवन भर साढ़े साती और ढैया",
    "Phase": "चरण", "From": "से", "To": "तक", "Your age": "आपकी आयु", "Next 12 months": "अगले 12 महीने", "Month": "माह", "Dasha chain": "दशा क्रम", "Tone": "स्वर", "Best area": "श्रेष्ठ क्षेत्र", "Care area": "ध्यान का क्षेत्र",
    "Year": "वर्ष", "Age": "आयु", "Dasha": "दशा", "Favourable": "अनुकूल", "Mixed": "मिश्रित", "Demanding": "कठिन",
    "10-year forecast heat-map (green = supportive, yellow = mixed, red = needs care)": "10 वर्ष का हीट-मैप (हरा = सहायक, पीला = मिश्रित, लाल = ध्यान चाहिए)",
    "Life-area strength (relative indicator, 0-100)": "जीवन-क्षेत्र बल (सापेक्ष संकेतक, 0-100)", "Planet strength (dignity + house + combustion)": "ग्रह बल (बल-स्थिति + भाव + अस्त)",
    "Vimshottari life timeline (120 years)": "विंशोत्तरी जीवन समयरेखा (120 वर्ष)", "Saved profiles (preview)": "सहेजी प्रोफ़ाइल (पूर्वावलोकन)", "Born": "जन्म", "Place": "स्थान", "Time": "समय", "Name": "नाम",
    "Lagna / Moon / Nakshatra": "लग्न / चंद्र / नक्षत्र", "not calculated yet": "अभी गणना नहीं हुई", "Chart comparison": "कुंडली तुलना", "Lagna": "लग्न", "Moon sign": "चंद्र राशि", "Sun sign": "सूर्य राशि", "Venus sign": "शुक्र राशि", "Mars sign": "मंगल राशि",
    "Koot": "कूट", "Score": "अंक", "Max": "अधिकतम", "Detail": "विवरण", "TOTAL": "कुल", "Number": "अंक", "Value": "मान", "Ruled by": "स्वामी", "Cycle": "चक्र", "Theme": "विषय", "Personal cycles": "व्यक्तिगत चक्र",
    "Pinnacles & Challenges (life stages)": "शिखर और चुनौतियाँ (जीवन चरण)", "Stage": "चरण", "Ages": "आयु", "Pinnacle": "शिखर", "Challenge": "चुनौती", "Number compatibility": "अंक अनुकूलता", "Harmony": "सामंजस्य",
    "Name-number harmony with your Life Path and Birth number": "आपके भाग्यांक और मूलांक से नामांक का सामंजस्य", "Expression": "अभिव्यक्ति", "vs Life Path": "भाग्यांक से", "vs Birth no.": "मूलांक से", "Harmony score": "सामंजस्य अंक",
    "Lo Shu Grid (digits of your DOB + driver + conductor)": "लो शू ग्रिड (जन्म तिथि के अंक + मूलांक + भाग्यांक)", "Numerology lucky guide": "अंक ज्योतिष शुभ मार्गदर्शन", "Name variant": "नाम की वर्तनी",
    "PANCHANG": "पंचांग", "Date": "तिथि", "Vara (weekday)": "वार", "Tithi": "तिथि", "Yoga": "योग", "Karana": "करण", "Sunrise": "सूर्योदय", "Sunset": "सूर्यास्त", "Rahu Kaal": "राहु काल", "Abhijit Muhurat": "अभिजीत मुहूर्त",
    "Day choghadiya": "दिन का चौघड़िया", "Night choghadiya": "रात का चौघड़िया", "Choghadiya": "चौघड़िया", "Quality": "गुणवत्ता", "Planetary hours (Hora)": "ग्रह होरा", "Hora lord": "होरा स्वामी", "Good for": "किसके लिए अच्छा",
    "Inauspicious windows today": "आज के अशुभ समय", "Why": "क्यों", "Provider comparison (sidereal longitude, degrees)": "प्रदाता तुलना (निरयन भोगांश, अंश)", "max diff": "अधिकतम अंतर",
    "☸ TODAY'S GUIDE ☸": "☸ आज का मार्गदर्शन ☸", "Planet-by-planet": "ग्रह-दर-ग्रह",
    # ---- section banners and notes
    "▼ Good points, bad points, precautions & remedies for this page ▼": "▼ इस पृष्ठ के शुभ-अशुभ बिंदु, सावधानियाँ और उपाय ▼",
    "▼ What your running periods mean: good, bad, precautions & remedies ▼": "▼ आपकी चल रही दशाओं का अर्थ: शुभ, अशुभ, सावधानियाँ और उपाय ▼",
    "▼ How to read this chart: good points, bad points, precautions & remedies ▼": "▼ इस कुंडली को कैसे पढ़ें: शुभ-अशुभ बिंदु, सावधानियाँ और उपाय ▼",
    "▼ Planet-by-planet: good points, bad points, precautions & remedies ▼": "▼ ग्रह-दर-ग्रह: शुभ-अशुभ बिंदु, सावधानियाँ और उपाय ▼",
    "▼ House-by-house: good points, bad points, precautions & remedies ▼": "▼ भाव-दर-भाव: शुभ-अशुभ बिंदु, सावधानियाँ और उपाय ▼",
    "▼ Your key nakshatras and signs explained ▼": "▼ आपके प्रमुख नक्षत्र और राशियों की व्याख्या ▼",
    "▼ Each koot explained: good, bad, precautions & how to improve ▼": "▼ हर कूट की व्याख्या: शुभ, अशुभ, सावधानियाँ और सुधार ▼",
    "▼ How to use this Panchang: good points, bad points, precautions ▼": "▼ इस पंचांग का उपयोग कैसे करें: शुभ-अशुभ बिंदु, सावधानियाँ ▼",
    "▼ Each transit explained: good, bad, precautions & remedies ▼": "▼ हर गोचर की व्याख्या: शुभ, अशुभ, सावधानियाँ और उपाय ▼",
    "▼ In your chart: good points, bad points, precautions & remedies ▼": "▼ आपकी कुंडली में: शुभ-अशुभ बिंदु, सावधानियाँ और उपाय ▼",
    "numbers = sign (1=Aries ... 12=Pisces); ᴿ = retrograde": "संख्या = राशि (1=मेष ... 12=मीन); ᴿ = वक्री",
    "These are relative indicators built from house lords, dignity, aspects and combustion - use them to see where you are naturally strong and where effort is needed.":
        "ये भाव-स्वामी, बल-स्थिति, दृष्टि और अस्त से बने सापेक्ष संकेतक हैं - इनसे देखें कि आप स्वाभाविक रूप से कहाँ मजबूत हैं और कहाँ प्रयास चाहिए।",
    "Method: running Mahadasha-Antardasha-Pratyantardasha lords scored for each life area + Jupiter/Saturn transit from your Moon.":
        "विधि: चल रही महादशा-अंतर्दशा-प्रत्यंतर दशा के स्वामियों को हर जीवन-क्षेत्र के लिए अंकित किया गया + आपके चंद्र से गुरु/शनि गोचर।",
    "Gemstones are a cultural/spiritual tradition, not a guaranteed remedy. They can be expensive and, by tradition, a wrongly chosen stone is said to backfire - so many astrologers advise a trial and a second opinion before buying.":
        "रत्न एक सांस्कृतिक/आध्यात्मिक परंपरा हैं, गारंटीशुदा उपाय नहीं। ये महँगे हो सकते हैं और परंपरा में गलत रत्न उलटा असर करने वाला माना जाता है - इसलिए कई ज्योतिषी खरीदने से पहले परख और दूसरी राय की सलाह देते हैं।",
    "Stones to avoid or use only with expert advice": "वे रत्न जिनसे बचें या केवल विशेषज्ञ सलाह से पहनें", "About your running dasha": "आपकी चल रही दशा के बारे में", "General guidance": "सामान्य मार्गदर्शन",
    "Every day": "प्रतिदिन", "Second person": "दूसरा व्यक्ति", "saved profile": "सहेजी प्रोफ़ाइल", "enter new details": "नया विवरण भरें",
    "Yoni and Vashya use simplified scoring (see README). Verify with a full table before any real decision. Compatibility scores are tradition, not a verdict on a relationship.":
        "योनि और वश्य में सरलीकृत अंकन है (README देखें)। किसी वास्तविक निर्णय से पहले पूरी तालिका से जाँचें। मिलान अंक परंपरा हैं, संबंध पर फ़ैसला नहीं।",
    "Moon signs are": "चंद्र राशियाँ", "apart (counted from": "की दूरी पर (गिनती",
    "Open the other options for a full explanation of each number.": "हर अंक की पूरी व्याख्या के लिए अन्य विकल्प खोलें।",
    "Precaution: lucky items are gentle reminders, never guarantees; don't spend heavily on them. Improve: use the colour in clothing/workspace on the lucky day and practise the number's strengths.":
        "सावधानी: शुभ वस्तुएँ सौम्य स्मरण हैं, गारंटी नहीं; इन पर भारी खर्च न करें। सुधार: शुभ दिन वस्त्र/कार्यस्थल में वही रंग उपयोग करें और अंक की शक्तियों का अभ्यास करें।",
    "Enter name spellings to compare (e.g. your current name and variants). Empty line to finish.": "तुलना के लिए नाम की वर्तनियाँ लिखें (जैसे आपका वर्तमान नाम और रूप)। समाप्त करने के लिए खाली पंक्ति।",
    "Good: a friendly/same expression number supports your core numbers. Bad: tense combinations feel like friction. Precaution: don't legally change your name for numerology alone; consider adding only a small spelling variant for signatures. Higher score = more harmonious, not 'luckier'.":
        "शुभ: मित्र/समान अभिव्यक्ति अंक आपके मूल अंकों को सहारा देता है। अशुभ: तनावपूर्ण संयोग घर्षण जैसा लगता है। सावधानी: केवल अंक ज्योतिष के लिए नाम कानूनी रूप से न बदलें; हस्ताक्षर में केवल छोटा वर्तनी-भेद जोड़ने पर विचार करें। अधिक अंक = अधिक सामंजस्य, 'अधिक भाग्यशाली' नहीं।",
    "Good: friendly/same numbers support easy understanding. Bad: 'tense' pairs need patience. Improve: learn the other number's strengths, use direct, kind communication. Simplified planetary friendships are used here; real relationships depend on far more.":
        "शुभ: मित्र/समान अंक आसान समझ देते हैं। अशुभ: 'तनावपूर्ण' जोड़ों में धैर्य चाहिए। सुधार: दूसरे अंक की शक्तियाँ समझें, सीधा और दयालु संवाद रखें। यहाँ सरलीकृत ग्रह-मित्रता है; वास्तविक संबंध इससे कहीं अधिक पर निर्भर हैं।",
    "Pick a number to read (or A for all)": "पढ़ने के लिए अंक चुनें (या सभी के लिए A)", "Other person's date of birth DD/MM/YYYY": "दूसरे व्यक्ति की जन्म तिथि DD/MM/YYYY",
    "Times are local to the place shown. Tithi/yoga/karana are for the instant shown.": "समय दिखाए गए स्थान के स्थानीय हैं। तिथि/योग/करण दिखाए गए क्षण के हैं।",
    "Choghadiya divides day and night into 8 slots each. Amrit/Shubh/Labh are favourable; Kaal/Rog/Udveg are avoided for new starts. Precaution: it is a guide for timing, not a rule - urgent or ethical needs matter more. Improve: do routine tasks in neutral slots; reserve good slots for important starts.":
        "चौघड़िया दिन और रात को 8-8 खंडों में बाँटता है। अमृत/शुभ/लाभ अनुकूल हैं; काल/रोग/उद्वेग नई शुरुआत के लिए टाले जाते हैं। सावधानी: यह समय का मार्गदर्शन है, नियम नहीं - अत्यावश्यक या नैतिक ज़रूरतें अधिक मायने रखती हैं। सुधार: सामान्य कार्य सम खंडों में करें; महत्वपूर्ण शुरुआत के लिए शुभ खंड रखें।",
    "Each hora is ruled by one planet; use it to match the task to the planet's nature. Precaution: avoid starting important contracts in Mars/Saturn hora unless the task suits them.":
        "हर होरा का एक ग्रह स्वामी होता है; कार्य को ग्रह के स्वभाव से मिलाएँ। सावधानी: मंगल/शनि होरा में महत्वपूर्ण अनुबंध शुरू न करें जब तक कार्य उनके अनुकूल न हो।",
    "Slots avoid Rahu Kaal, Yamaganda and Gulika, and prefer a matching planetary hora. Treat it as a gentle guide, not a guarantee.": "खंड राहु काल, यमगण्ड और गुलिक से बचते हैं और मेल खाते ग्रह-होरा को प्राथमिकता देते हैं। इसे मार्गदर्शन मानें, गारंटी नहीं।",
    "Choose an activity": "कार्य चुनें", "Best remaining slots today for:": "आज के शेष श्रेष्ठ समय:", "Date DD/MM/YYYY": "तिथि DD/MM/YYYY", "City": "शहर",
    "Sunrise/sunset unavailable (polar day/night or missing local engine).": "सूर्योदय/सूर्यास्त उपलब्ध नहीं (ध्रुवीय दिन/रात या स्थानीय इंजन अनुपस्थित)।", "Sunrise/sunset unavailable - timing windows skipped.": "सूर्योदय/सूर्यास्त उपलब्ध नहीं - समय-खंड छोड़े गए।",
    "R = retrograde. Aspects are sign-based graha drishti (houses counted from the planet). Strength is a simple indicator (dignity + house + combustion), not Shadbala.":
        "R = वक्री। दृष्टियाँ राशि-आधारित ग्रह दृष्टि हैं (भाव ग्रह से गिने गए)। बल एक सरल संकेतक है (बल-स्थिति + भाव + अस्त), षड्बल नहीं।",
    "Method: classical gochar (favourable houses from natal Moon) and Tara Bala. Vedha not applied.": "विधि: शास्त्रीय गोचर (जन्म चंद्र से अनुकूल भाव) और तारा बल। वेध लागू नहीं।",
    "Profile # to delete (Enter to cancel)": "हटाने के लिए प्रोफ़ाइल # (रद्द करने के लिए Enter)", "Profile # to preview (Enter to cancel)": "पूर्वावलोकन के लिए प्रोफ़ाइल # (रद्द करने के लिए Enter)",
    "[Enter] Load this profile   [D] Delete it   [B] Back": "[Enter] यह प्रोफ़ाइल लोड करें   [D] हटाएँ   [B] वापस", "Profile and its cached charts deleted.": "प्रोफ़ाइल और उसकी सहेजी कुंडलियाँ हटाई गईं।",
    "Delete permanently? [y/N]": "स्थायी रूप से हटाएँ? [y/N]", "Search a planet, yoga, house or nakshatra": "ग्रह, योग, भाव या नक्षत्र खोजें",
    "Differences above ~0.01° usually mean different ayanamsa/node settings or a different time base.": "~0.01° से अधिक अंतर का अर्थ प्रायः भिन्न अयनांश/नोड सेटिंग या भिन्न समय-आधार होता है।",
    "Delete ALL saved profiles and cached charts? Type DELETE to confirm": "सभी सहेजी प्रोफ़ाइल और कुंडलियाँ हटाएँ? पुष्टि के लिए DELETE लिखें", "All saved profiles and charts deleted.": "सभी सहेजी प्रोफ़ाइल और कुंडलियाँ हटाई गईं।",
    "Local saving of profiles/charts is now": "प्रोफ़ाइल/कुंडली का स्थानीय सहेजना अब", "Current:": "वर्तमान:", "Local saving": "स्थानीय सहेजना", "Language:": "भाषा:", "View:": "दृश्य:",
    "Provider": "प्रदाता", "Ayanamsa": "अयनांश", "Node": "नोड", "Chart": "कुंडली शैली", "Sade Sati & Dhaiya": "साढ़े साती और ढैया",
    "Method: classical": "विधि: शास्त्रीय", "Weak": "कमज़ोर", "Strong": "मजबूत",
    "Provider": "प्रदाता", "Sade Sati": "साढ़े साती", "Dhaiya": "ढैया",

    # ---- Text labels (life / learn / numerology / today)
    "In YOUR chart: ": "आपकी कुंडली में: ", "Why (from your chart): ": "क्यों (आपकी कुंडली से): ", "What it means: ": "इसका अर्थ: ", "Example: ": "उदाहरण: ", "What you can do: ": "आप क्या कर सकते हैं: ",
    "Chart facts\n": "कुंडली के तथ्य\n", "Focus: ": "ध्यान: ", "Practical steps\n": "व्यावहारिक कदम\n", "Avoid\n": "इनसे बचें\n", "\n\nBest upcoming windows for this area\n": "\n\nइस क्षेत्र के लिए आगामी श्रेष्ठ अवसर\n",
    "Every day\n": "प्रतिदिन\n", "FOLLOW\n": "अपनाएँ\n", "AVOID\n": "टालें\n", "Why this stone: ": "यह रत्न क्यों: ", "What it does (tradition): ": "यह क्या करता है (परंपरा): ",
    "How it's traditionally worn: ": "इसे परंपरा से कैसे पहनते हैं: ", "Lower-cost substitute (upratna): ": "कम खर्च का विकल्प (उपरत्न): ", "Drawback to know: ": "जानने योग्य हानि: ",
    "results are not guaranteed; poor quality or wrong stone is traditionally said to aggravate the planet's negative side.": "परिणाम की गारंटी नहीं; खराब गुणवत्ता या गलत रत्न परंपरा से ग्रह के नकारात्मक पक्ष को बढ़ाने वाला माना जाता है।",
    "Theme: ": "विषय: ", "Benefits: ": "लाभ: ", "Drawbacks: ": "हानि: ", "Advice: ": "सलाह: ", "Lucky numbers: ": "शुभ अंक: ", "Lucky dates of the month: ": "माह की शुभ तिथियाँ: ", "Lucky colours: ": "शुभ रंग: ",
    "Lucky day / direction / metal / gem (tradition): ": "शुभ दिन / दिशा / धातु / रत्न (परंपरा): ", "Panchang: ": "पंचांग: ", "Your day (from your Moon): ": "आपका दिन (आपके चंद्र से): ", "Avoid today: ": "आज टालें: ",
    "\nAvoid starting things during: ": "\nइन समयों में कार्य शुरू न करें: ", "Best slots for important work: ": "महत्वपूर्ण कार्य के श्रेष्ठ समय: ", "Mantra of the day (": "आज का मंत्र (",
    "Meaning: ": "अर्थ: ", "Benefits when strong: ": "मजबूत होने पर लाभ: ", "Drawbacks when weak: ": "कमज़ोर होने पर हानि: ", "How to improve: ": "सुधार कैसे करें: ", "Benefit when supported: ": "सहायक होने पर लाभ: ",
    "Drawback when afflicted: ": "पीड़ित होने पर हानि: ", "Nature: ": "स्वभाव: ", "Strengths: ": "शक्तियाँ: ", "Weaknesses: ": "कमज़ोरियाँ: ", "What it is: ": "यह क्या है: ", "Benefit: ": "लाभ: ", "Drawback: ": "हानि: ", "Tip: ": "सुझाव: ",
    "Pick a number": "अंक चुनें", "Planet - number (or A for all)": "ग्रह - संख्या (या सभी के लिए A)", "House - number (or A for all)": "भाव - संख्या (या सभी के लिए A)", "Sign - number (or A for all)": "राशि - संख्या (या सभी के लिए A)",
    "Nakshatra - number (or A for all)": "नक्षत्र - संख्या (या सभी के लिए A)", "Yoga/Dosha - number (or A for all)": "योग/दोष - संख्या (या सभी के लिए A)", "Dasha - number (or A for all)": "दशा - संख्या (या सभी के लिए A)",
    "Not quite - it's": "सही नहीं - यह है", "Score:": "अंक:", "(type the planet; 0 to quit)": "(ग्रह का नाम लिखें; 0 से बाहर)", "Which planet is described as:": "किस ग्रह का वर्णन है:",
    "Improvement plan by area": "क्षेत्र अनुसार सुधार योजना", "Improvement plan: ": "सुधार योजना: ", "All areas, weakest first": "सभी क्षेत्र, सबसे कमज़ोर पहले", "current indicator": "वर्तमान संकेतक",
    "strongest planets": "सबसे मजबूत ग्रह", "strengths found.": "शक्तियाँ मिलीं।", "areas needing attention.": "ध्यान चाहने वाले क्षेत्र।",
    "Each card shows why it appears in your chart, what it means for you, a real-life example, and how to use it.": "हर कार्ड बताता है कि यह आपकी कुंडली में क्यों है, आपके लिए इसका क्या अर्थ है, एक वास्तविक उदाहरण और इसका उपयोग कैसे करें।",
    "These are not 'bad luck' - they show where conscious effort pays off most. Each card ends with what you can do.": "ये 'बुरी किस्मत' नहीं हैं - ये दिखाते हैं कि सचेत प्रयास का सबसे अधिक फल कहाँ मिलेगा। हर कार्ड के अंत में बताया गया है कि आप क्या कर सकते हैं।",
    "Everything here is traditional astrology turned into practical guidance: indicators and tendencies, not guarantees. It cannot replace medical, legal, financial or professional advice.":
        "यहाँ सब कुछ पारंपरिक ज्योतिष को व्यावहारिक मार्गदर्शन में ढालकर दिया गया है: संकेतक और प्रवृत्तियाँ, गारंटी नहीं। यह चिकित्सकीय, कानूनी, वित्तीय या पेशेवर सलाह का विकल्प नहीं है।",
    "Astrology cannot diagnose disease or predict medical outcomes. Everything here is traditional symbolism only. For any health concern, please consult a qualified medical professional.":
        "ज्योतिष रोग का निदान या चिकित्सकीय परिणामों की भविष्यवाणी नहीं कर सकता। यहाँ सब कुछ केवल पारंपरिक प्रतीकवाद है। किसी भी स्वास्थ्य चिंता के लिए योग्य चिकित्सक से परामर्श लें।",
    "Predictions are rule-based readings of real transit positions against your natal Moon - tendencies, not certainties.": "भविष्यफल आपके जन्म चंद्र के सापेक्ष वास्तविक गोचर स्थितियों के नियम-आधारित पाठ हैं - प्रवृत्तियाँ, निश्चितताएँ नहीं।",
    "Numerology is a separate traditional system from astrology and is interpretive only. Name numbers depend on the exact spelling used (Pythagorean system, A=1 ... I=9, J=1 ...). Use it for self-reflection, not for decisions about health, money or relationships.":
        "अंक ज्योतिष ज्योतिष से अलग एक पारंपरिक पद्धति है और केवल व्याख्यात्मक है। नामांक प्रयुक्त वर्तनी पर निर्भर करता है (पाइथागोरस पद्धति, A=1 ... I=9, J=1 ...)। इसे आत्म-चिंतन के लिए उपयोग करें, स्वास्थ्य, धन या संबंधों के निर्णयों के लिए नहीं।",
    "Pythagorean system (A=1...I=9, J=1...). Numerology is separate from the astrological calculations and is interpretive only.": "पाइथागोरस पद्धति (A=1...I=9, J=1...)। अंक ज्योतिष ज्योतिषीय गणनाओं से अलग और केवल व्याख्यात्मक है।",
    "Privacy:": "गोपनीयता:", "Language: English": "भाषा: English", "Language": "भाषा",

    "VEDIC ASTRA": "वैदिक अस्त्र", "Lagna Chart (D1 - Rashi)": "लग्न कुंडली (D1 - राशि)", "Navamsa Chart (D9)": "नवांश कुंडली (D9)", "Bhava Chalit (equal-house)": "भाव चलित (सम-भाव)",
    "Next 7 days": "अगले 7 दिन", "This month (Sun/Mars/Mercury/Venus)": "इस माह (सूर्य/मंगल/बुध/शुक्र)", "This year (Jupiter/Saturn/Nodes)": "इस वर्ष (गुरु/शनि/नोड)", "Today": "आज",
    "Upcoming planetary movements (next ~30 months, +/- 15 days)": "आगामी ग्रह परिवर्तन (अगले ~30 माह, +/- 15 दिन)", "Sade Sati: not running.": "साढ़े साती: अभी नहीं चल रही।", "Dhaiya: not running.": "ढैया: अभी नहीं चल रही।",
    "Sade Sati: not running now.": "साढ़े साती: अभी नहीं चल रही।", "Dhaiya: not running now.": "ढैया: अभी नहीं चल रही।", "Manglik Dosha": "मांगलिक दोष", "Mahadasha: ": "महादशा: ",
    "now": "अब", "◄ now": "◄ अब",

    "Focus": "विषय-केंद्र", "No.": "क्र.", "You": "आप", "Other": "दूसरा", "Missing numbers:": "अनुपस्थित अंक:", "Repeated 3+:": "3+ बार दोहराए:", "Numerology overview - ": "अंक ज्योतिष सार - ",
    "Your personal months in ": "आपके व्यक्तिगत माह - ", "Personal cycles": "व्यक्तिगत चक्र", "Personal year ": "व्यक्तिगत वर्ष ", "Personal month ": "व्यक्तिगत माह ", "Personal day ": "व्यक्तिगत दिन ",
    "Birth number": "मूलांक", "Life Path": "भाग्यांक", "Destiny number": "भाग्यांक", "Name number": "नामांक", "Soul urge (vowels)": "आत्मा की इच्छा (स्वर)", "Personality (consonants)": "व्यक्तित्व (व्यंजन)", "Maturity number": "परिपक्वता अंक",
}
