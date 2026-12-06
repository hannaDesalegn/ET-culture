"""
Starting data for the exhibition.

Base list: peoples recognized in the 2007 Ethiopian census.
Branches: assigned from linguistic classification (Glottolog, Oxford Handbook of
Ethiopian Languages, Britannica). Where the public census table and the
linguistic classification disagree, the entry has a review note.

EVERY entry starts with needs_review=True. Check names (especially self-names
and Amharic spellings) with people from each culture before marking reviewed.
"""

FAMILIES = [
    ("Afroasiatic", 1),
    ("Nilo-Saharan", 2),
]

BRANCHES = [
    # (name, family, order, intro)
    ("Semitic", "Afroasiatic", 1,
     "Spoken mainly in the north and centre of the country. Ge'ez, the classical "
     "language of the Ethiopic script, belongs here, along with Amharic, Tigrinya, "
     "the Gurage languages and Harari."),
    ("Cushitic", "Afroasiatic", 2,
     "The branch with the most speakers in Ethiopia. Oromo is the largest language, "
     "followed by Somali and Afar. It also includes the Agaw languages of the north "
     "and the Highland East Cushitic languages such as Sidama, Hadiyya and Kambaata."),
    ("Omotic", "Afroasiatic", 3,
     "Named after the Omo River in the southwest, where these languages developed. "
     "Spoken almost only in Ethiopia. Linguists still debate exactly where Omotic "
     "fits; until the 1960s it was counted as part of Cushitic."),
    ("Surmic", "Nilo-Saharan", 1,
     "Spoken in the southwest lowlands and along the Omo and the South Sudan border."),
    ("Nilotic", "Nilo-Saharan", 2,
     "Spoken in the western lowlands, especially Gambela. Several of these peoples "
     "also live across the border in South Sudan or Kenya."),
    ("Koman", "Nilo-Saharan", 3,
     "Small languages of the western border area."),
    ("Berta", "Nilo-Saharan", 4,
     "The Berta language of the western border, often treated as its own small family."),
    ("Gumuz", "Nilo-Saharan", 5,
     "The Gumuz language of the western lowlands, often treated as its own small family."),
    ("Kunama", "Nilo-Saharan", 6,
     "Spoken in the far north west, near the Eritrean border."),
]

# (name, self_name, amharic_name, language, branch or None, review_note)
CULTURES = [
    # Semitic
    ("Amhara", "", "አማራ", "Amharic", "Semitic", ""),
    ("Tigrayans", "Tigray", "ትግራይ", "Tigrinya", "Semitic", ""),
    ("Gurage", "", "ጉራጌ", "Gurage languages", "Semitic", ""),
    ("Silt'e", "", "ስልጤ", "Silt'e", "Semitic", ""),
    ("Argobba", "", "አርጎባ", "Argobba", "Semitic", ""),
    ("Harari", "", "ሐረሪ", "Harari", "Semitic", "Check self-name (Gēy usu')."),
    ("Beta Israel", "", "ቤተ እስራኤል", "Amharic, Tigrinya", "Semitic",
     "Ethno-religious community; listed under Semitic by the language they speak. Confirm how to present."),

    # Cushitic
    ("Oromo", "Oromoo", "ኦሮሞ", "Afaan Oromoo", "Cushitic", ""),
    ("Somali", "Soomaali", "ሶማሌ", "Somali", "Cushitic", ""),
    ("Afar", "Qafar", "አፋር", "Afar", "Cushitic", ""),
    ("Sidama", "Sidaama", "ሲዳማ", "Sidaamu Afoo", "Cushitic", ""),
    ("Hadiya", "", "ሀዲያ", "Hadiyya", "Cushitic", ""),
    ("Kambaata", "", "ከምባታ", "Kambaata", "Cushitic", ""),
    ("Gedeo", "", "ጌዴኦ", "Gedeo", "Cushitic", ""),
    ("Alaba", "", "አላባ", "Alaba", "Cushitic", ""),
    ("Burji", "", "ቡርጂ", "Burji", "Cushitic", ""),
    ("Kebena", "", "", "Kebena", "Cushitic", ""),
    ("Tembaro", "", "", "Kambaata (Tembaro dialect)", "Cushitic",
     "Public census table lists Omotic; Tembaro speak a Kambaata variety (Cushitic). Verify."),
    ("Mareqo", "Libido", "", "Libido", "Cushitic",
     "Public census table lists Omotic; Libido is Highland East Cushitic. Verify."),
    ("Agaw-Awi", "Awi", "አገው አዊ", "Awngi", "Cushitic", ""),
    ("Agaw-Hamyra", "Xamir", "አገው ኽምራ", "Xamtanga", "Cushitic", ""),
    ("Irob", "", "ኢሮብ", "Saho", "Cushitic", ""),
    ("Konso", "", "ኮንሶ", "Konso", "Cushitic", ""),
    ("Gidole", "", "", "Dirasha", "Cushitic", "May be the same people as 'Dirashe' in the census. Verify."),
    ("Dirashe", "", "", "Dirasha", "Cushitic",
     "Public census table lists Omotic; Dirasha is Cushitic. May duplicate 'Gidole'. Verify."),
    ("Arbore", "", "", "Arbore", "Cushitic", ""),
    ("Daasanach", "", "ዳሰነች", "Daasanach", "Cushitic", ""),
    ("Gabra", "", "", "Oromo (Gabra dialect)", "Cushitic", "Census figure in public table looks wrong. Verify."),
    ("Tsamai", "Ts'amakko", "", "Ts'amakko", "Cushitic",
     "Public census table lists Omotic; Ts'amakko is a Dullay (Cushitic) language. Verify."),
    ("Debase/Gawwada", "Gawwada", "", "Gawwada", "Cushitic",
     "Public census table lists Omotic; Gawwada is Dullay (Cushitic). Verify."),
    ("Mossiye", "", "", "Bussa", "Cushitic", "Verify language."),
    ("Kusumie", "", "", "", "Cushitic", "Verify language."),

    # Omotic
    ("Welayta", "Wolaytta", "ወላይታ", "Wolaytta", "Omotic", ""),
    ("Gamo", "", "ጋሞ", "Gamo", "Omotic", ""),
    ("Goffa", "", "ጎፋ", "Gofa", "Omotic", ""),
    ("Dawro", "", "ዳውሮ", "Dawro", "Omotic", ""),
    ("Konta", "", "ኮንታ", "Konta", "Omotic", ""),
    ("Kafficho", "Kafa", "ካፊቾ", "Kafa (Kafinoonoo)", "Omotic", ""),
    ("Shekecho", "", "ሸኮቾ", "Shekkacho", "Omotic", ""),
    ("Bench", "", "ቤንች", "Bench", "Omotic", ""),
    ("Sheko", "", "ሼኮ", "Sheko", "Omotic", ""),
    ("Yem", "", "የም", "Yemsa", "Omotic", ""),
    ("Dizi", "", "ዲዚ", "Dizi", "Omotic", ""),
    ("Nao", "", "", "Nayi", "Omotic", ""),
    ("Shinasha", "Boro", "ሺናሻ", "Boro (Shinasha)", "Omotic", ""),
    ("Basketo", "", "ባስኬቶ", "Basketo", "Omotic", ""),
    ("Oyda", "", "", "Oyda", "Omotic", ""),
    ("Zeyese", "", "", "Zayse", "Omotic", ""),
    ("Koore", "", "ኮሬ", "Koorete", "Omotic", ""),
    ("Male", "", "ማሌ", "Male", "Omotic", ""),
    ("Kontoma", "", "", "", "Omotic", "Verify language."),
    ("Chara", "", "", "Chara", "Omotic",
     "Public census table lists Cushitic; Chara is usually classed as Omotic. Verify."),
    ("Mao", "", "ማኦ", "Mao languages", "Omotic", ""),
    ("Mashola", "", "", "", "Omotic", "Verify language."),
    ("She", "", "", "", "Omotic", "Verify language."),
    ("Werji", "", "", "", "Omotic", "Verify language and branch."),
    ("Aari", "", "አሪ", "Aari", "Omotic", ""),
    ("Hamar", "Hamer", "ሐመር", "Hamer-Banna", "Omotic", ""),
    ("Karo", "", "ካሮ", "Karo", "Omotic", ""),
    ("Dime", "", "ዲሜ", "Dime", "Omotic", ""),

    # Nilo-Saharan
    ("Me'en", "", "መኤን", "Me'en", "Surmic", ""),
    ("Mursi", "", "ሙርሲ", "Mursi", "Surmic", ""),
    ("Surma", "Suri", "ሱርማ", "Suri", "Surmic", ""),
    ("Bodi", "", "ቦዲ", "Me'en (Bodi)", "Surmic", ""),
    ("Kwegu", "", "", "Kwegu", "Surmic", "May be the same people as 'Bacha (Kwego)'. Verify."),
    ("Bacha (Kwego)", "", "", "Kwegu", "Surmic", "May duplicate 'Kwegu'. Verify."),
    ("Majangir", "Majang", "መጃንግ", "Majang", "Surmic", ""),
    ("Murle", "", "", "Murle", "Surmic", ""),
    ("Zelmam", "", "", "", "Surmic", "Verify language."),
    ("Anuak", "Anywaa", "አኙዋክ", "Anywaa", "Nilotic", ""),
    ("Nuer", "Naath", "ኑዌር", "Nuer", "Nilotic", ""),
    ("Nyangatom", "", "ንያንጋቶም", "Nyangatom", "Nilotic", ""),
    ("Komo", "", "ኮሞ", "Komo", "Koman", ""),
    ("Qewama", "Kwama", "", "Kwama", "Koman", ""),
    ("Shita/Upo", "Opuo", "", "Opuo", "Koman", "Verify branch."),
    ("Berta", "", "በርታ", "Berta", "Berta", ""),
    ("Gumuz", "", "ጉሙዝ", "Gumuz", "Gumuz", ""),
    ("Kunama", "", "ኩናማ", "Kunama", "Kunama", ""),

    # Not yet classified here (census lists no clear grouping)
    ("Donga", "", "", "", None, "Census table lists Nilo-Saharan; language unclear. Verify."),
    ("Qechem", "", "", "", None, "Census table lists Nilo-Saharan; language unclear. Verify."),
    ("Messengo", "", "", "", None, "May be another name for Majang. Verify."),
    ("Brayle", "", "", "", None, "Grouping unknown in census table. Verify."),
    ("Fedashe", "", "", "", None, "Grouping unknown in census table. Verify."),
    ("Gebato", "", "", "", None, "Grouping unknown in census table. Verify."),
    ("Gedicho", "", "", "", None, "Grouping unknown in census table. Verify."),
    ("Mere", "", "", "", None, "Grouping unknown in census table. Verify."),
]

THEMES = [
    ("Coffee ceremony", ""),
    ("New Year and holidays", ""),
    ("Weddings", ""),
    ("Music and dance", ""),
    ("Food", ""),
    ("Clothing and crafts", ""),
]

SOURCE_NOTE = (
    "Name: 2007 Ethiopian census list of ethnic groups. "
    "Branch: Glottolog / Oxford Handbook of Ethiopian Languages. "
    "Amharic name and self-name: to confirm with members of the community."
)
