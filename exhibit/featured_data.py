"""
Featured cultures: researched content, photos and quiz questions.

Every statement here comes from the sources listed for that culture.
Photos are hosted on Wikimedia Commons under the licence shown; the site
credits the author and links to the file page.
"""

FEATURED = [
    {
        "name": "Oromo",
        "hook": "Gadaa, a system of self-government that hands over power every eight years",
        "recognition": "Gadaa system, UNESCO Intangible Cultural Heritage, 2016",
        "summary": (
            "The Oromo are the largest people in Ethiopia and speak Afaan Oromoo, a Cushitic language. "
            "Their best-known institution is Gadaa, a way of governing society that grew out of generations "
            "of community experience."
        ),
        "traditions": (
            "Gadaa organises society into five classes. Each class moves through a series of grades, and one "
            "of them holds authority at a time, with a chairperson, officials and an assembly. Leadership "
            "rotates every eight years.\n\n"
            "Gadaa reaches beyond politics. It covers conflict resolution, compensation and moral conduct, and "
            "its history, laws, rituals, time reckoning and rules of conduct are taught by oral historians. "
            "Children learn about it at home and at school.\n\n"
            "Gadaa has its own institution for women, Siinqee. On her wedding day a woman receives a thin "
            "stick, the siinqee, from her mother. It stands for her rights and for peace: when a woman's "
            "rights are violated, women gather carrying their siinqee, and women who hold it act as "
            "mediators in conflicts."
        ),
        "festivals": (
            "Irreecha is the Oromo thanksgiving to Waaqa, the Creator, held at the end of the rainy season, "
            "around the turn of September and October. People walk to sacred lakes carrying fresh green grass "
            "and flowers, dip them into the water and sprinkle themselves as a sign of thanks and renewal.\n\n"
            "The biggest gatherings are at Hora Arsadi in Bishoftu, the traditional heart of the festival, and "
            "at Hora Finfinnee in Addis Ababa, led by the Abbaa Gadaas with songs and dancing."
        ),
        "sources": [
            ("UNESCO: Gada system, an indigenous democratic socio-political system of the Oromo",
             "https://ich.unesco.org/en/RL/gada-system-an-indigenous-democratic-socio-political-system-of-the-oromo-01164"),
            ("Wikimedia Commons: Irreecha Festival", "https://commons.wikimedia.org/wiki/File:Irreecha_Festival.jpg"),
            ("allAfrica: Irreechaa cements togetherness (2024)", "https://allafrica.com/stories/202410030613.html"),
            ("The Reporter: Irreechaa at Hora Arsadi", "https://www.thereporterethiopia.com/42099/"),
            ("UNESCO: Gada system, nomination file", "https://webarchive.unesco.org/web/20200701125538/https://ich.unesco.org/doc/src/30581.pdf"),
            ("Jimma University: The role of the Siiqqee institution", "https://ejhs.ju.edu.et/index.php/gadaa/article/view/2495"),
        ],
        "photos": [
            ("Irreecha Festival.jpg", "Irreecha, the Oromo thanksgiving festival", "Mohammed Kassahun", "CC BY-SA 4.0"),
            ("Oromo Cultural dressing.jpg", "Oromo cultural dress and adornment", "Mekonnen B. Gedefa", "CC BY-SA 4.0"),
        ],
        "quiz": ("Which people govern themselves through Gadaa, where leadership changes every eight years?",
                 "Gadaa is the Oromo system of governance, inscribed by UNESCO in 2016."),
    },
    {
        "name": "Sidama",
        "hook": "A New Year whose date is read from the stars",
        "recognition": "Fichee-Chambalaalla, UNESCO Intangible Cultural Heritage, 2015",
        "summary": (
            "The Sidama live in southern Ethiopia, with Hawassa as their main city, and speak Sidaamu Afoo, "
            "a Cushitic language. Their New Year, Fichee-Chambalaalla, has become a unifying symbol of the "
            "Sidama people."
        ),
        "festivals": (
            "Every year, elders who study the stars decide when the new year begins and announce the date to "
            "the clans.\n\n"
            "Oral tradition links Fichee to a married woman who visited her parents once a year, bringing "
            "buurisame, a dish of enset, milk and butter, which was shared with the neighbours. The days before "
            "the festival are a time to let go of grudges and make peace. Chambalaalla, the high point of the "
            "festival, is dedicated to children, livestock and nature."
        ),
        "sources": [
            ("UNESCO: Fichee-Chambalaalla, New Year festival of the Sidama people",
             "https://ich.unesco.org/en/RL/fichee-chambalaalla-new-year-festival-of-the-sidama-people-01054"),
            ("ENA: Sidama community welcomes New Year (2026)", "https://www.ena.et/web/eng/w/eng_8490306"),
            ("allAfrica: Fichee-Cambalaalla (2025)", "https://allafrica.com/stories/202503270529.html"),
        ],
        "photos": [
            ("Fichchee- The New Year of Sidama- The Sidama people celebrate the festival en mass in their sacred place called Gudumale which is located on the beautiful city of Hawassa- 2013-12-18 17-37.jpg",
             "Fichee celebrations at Gudumale, Hawassa", "Kebede Asefa", "CC BY-SA 3.0"),
        ],
        "quiz": ("Fichee-Chambalaalla, whose date elders set by watching the stars, is the New Year of which people?",
                 "It is the Sidama New Year, inscribed by UNESCO in 2015."),
    },
    {
        "name": "Welayta",
        "hook": "Gifaataa, the New Year that begins by settling old disputes",
        "recognition": "Gifaataa, UNESCO Intangible Cultural Heritage, 2025",
        "summary": (
            "The Wolaytta live in southern Ethiopia and speak Wolaytta, an Omotic language. Their New Year "
            "festival is called Gifaataa, which means “the beginning”."
        ),
        "festivals": (
            "Gifaataa falls between mid-September and early October. Before it begins, people clean their "
            "surroundings, travel home to their families and settle disputes peacefully, so that the new year "
            "starts without old quarrels.\n\n"
            "On the main day, families come together to share meat and local beer and to receive blessings "
            "from elders."
        ),
        "sources": [
            ("UNESCO: Gifaataa, Wolaita people New Year festival", "https://ich.unesco.org/en/RL/gifaataa-wolaita-people-new-year-festival-02315"),
            ("Wikipedia: Gifaataa", "https://en.wikipedia.org/wiki/Gifaataa"),
        ],
        "photos": [
            ("Wolayita.jpg", "Rural Wolaytta", "Mimi Abebayehu", "CC BY-SA 4.0"),
        ],
        "quiz": ("Gifaataa, meaning “the beginning”, is the New Year of which people?",
                 "Gifaataa is the Wolaytta New Year, inscribed by UNESCO in 2025."),
    },
    {
        "name": "Konso",
        "hook": "Stone terraces that turned dry, rocky hills into farmland",
        "recognition": "Konso Cultural Landscape, UNESCO World Heritage, 2011",
        "summary": (
            "The Konso live in the highlands of southern Ethiopia and speak a Cushitic language. Their hills "
            "are shaped by dry-stone terraces, built over hundreds of years and still farmed by the community "
            "that created them."
        ),
        "traditions": (
            "The terraces hold the soil in place, collect as much rain as possible and let the excess drain "
            "away. In places the stone walls rise up to five metres. Building and keeping them takes the "
            "whole community, which is why they also stand for Konso social cohesion.\n\n"
            "People live in walled towns on hilltops, circled by between one and six rings of stone wall. "
            "Stone stelae are raised every few years to mark the handover of responsibility from the older "
            "generation to the younger one, and carved wooden waka figures commemorate the dead."
        ),
        "food": (
            "Among the Konso and their Dirashe neighbours, cheka, a thick fermented drink brewed from sorghum "
            "and maize with leafy vegetables such as moringa and cabbage, is drunk every day as a staple food "
            "rather than only as a drink."
        ),
        "farming": (
            "Maize and many varieties of sorghum are the staple crops of the terraces, while cotton and coffee "
            "are grown to sell. Cattle, sheep and goats give meat and milk. A market is held every day at a "
            "different place outside one of the towns."
        ),
        "sources": [
            ("UNESCO World Heritage: Konso Cultural Landscape", "https://whc.unesco.org/en/list/1333"),
            ("UNESCO decision 35 COM 8B.18", "https://whc.unesco.org/en/decisions/4289"),
            ("Britannica: Konso", "https://www.britannica.com/topic/Konso"),
            ("Nutritional and alcoholic contents of cheka (2018)", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6261204"),
            ("Sunano (2016): Local beer as staple food in Dirasa and Konso", "https://www.jstage.jst.go.jp/article/jals/26/2/26_81/_article/-char/en"),
            ("Encyclopedia.com: Konso", "https://www.encyclopedia.com/humanities/encyclopedias-almanacs-transcripts-and-maps/konso"),
        ],
        "photos": [
            ("Agricultural terraces in the Konso Cultural Landscape.jpg", "Terraced fields in the Konso highlands", "JosepMGracia", "CC BY-SA 4.0"),
            ("Konso waka funerary statues at Konso Cultural Centre, Ethiopia.jpg", "Carved waka figures", "JosepMGracia", "CC BY-SA 4.0"),
            ("Hilltop Village (11549489463).jpg", "A walled hilltop village", "David Stanley", "CC BY 2.0", "traditions"),
            ("https://live.staticflickr.com/8057/8166735505_abfc612ab6.jpg", "Drinking cheka together in Konso", "Rod Waddington", "CC BY-SA 2.0", "food", "https://www.flickr.com/photos/64607715@N05/8166735505"),
            ("https://live.staticflickr.com/3886/15045438020_04da36d870_b.jpg", "A maize store in Konso", "Rod Waddington", "CC BY-SA 2.0", "farming", "https://www.flickr.com/photos/64607715@N05/15045438020"),
        ],
        "quiz": ("Which people built dry-stone terraces up to five metres high and live in walled hilltop towns?",
                 "The Konso Cultural Landscape was listed as a World Heritage Site in 2011."),
    },
    {
        "name": "Gedeo",
        "hook": "Layered forest farms with enset, coffee and ancient stelae",
        "recognition": "Gedeo Cultural Landscape, UNESCO World Heritage, 2023",
        "summary": (
            "The Gedeo live on the steep eastern slopes of the Rift Valley in southern Ethiopia and speak a "
            "Cushitic language. Their land is known for a way of farming that keeps the forest standing."
        ),
        "traditions": (
            "Gedeo agroforestry works in layers. Tall native trees shade enset, the main food crop, and coffee "
            "and other shrubs grow beneath. The system has fed a dense population for generations without "
            "clearing the hillsides.\n\n"
            "Forests on the hills are used for the rituals of the Gedeo religion. Along the ridges stand dense "
            "groups of ancient stone stelae, which the Gedeo respect and their elders look after. At Tuto Fela "
            "alone, about a hundred of these stones stand together."
        ),
        "sources": [
            ("UNESCO World Heritage: The Gedeo Cultural Landscape", "https://whc.unesco.org/en/list/1641"),
            ("UNESCO decision 45 COM 8B.6", "https://whc.unesco.org/en/decisions/8387"),
            ("ICOMOS: The Gedeo Cultural Landscape", "https://landscapes.icomos.org/?p=1749"),
        ],
        "photos": [
            ("Tutu Fella Megalithic Stele Site (11652904816).jpg", "Stelae at Tuto Fela", "David Stanley", "CC BY 2.0"),
        ],
        "quiz": ("Which people farm in layers, with enset and coffee growing under tall native trees?",
                 "Gedeo agroforestry is the heart of the Gedeo Cultural Landscape, listed in 2023."),
    },
    {
        "name": "Harari",
        "hook": "A walled city of 82 mosques and richly decorated houses",
        "recognition": "Harar Jugol, UNESCO World Heritage, 2006",
        "summary": (
            "The Harari live in Harar in eastern Ethiopia, a city they call Gēy, “the city”. "
            "They speak Harari, a Semitic language."
        ),
        "traditions": (
            "The old town, Harar Jugol, is enclosed by a wall built between the 13th and 16th centuries. "
            "Inside are 82 mosques, three of them from the 10th century, and 102 shrines. Harar is regarded "
            "as the fourth holy city of Islam.\n\n"
            "The Harari townhouse is famous for its interior. Its walls are lined with carved niches, and "
            "each part of the house has its own purpose."
        ),
        "sources": [
            ("UNESCO World Heritage: Harar Jugol, the Fortified Historic Town", "https://whc.unesco.org/en/list/1189"),
            ("UNESCO decision 30 COM 8B.34", "https://whc.unesco.org/en/decisions/?id_decision=1000"),
            ("UNESCO: Shuwalid festival", "https://ich.unesco.org/en/RL/shuwalid-festival-01845"),
            ("ENA: UNESCO inscribes Shuwalid festival (2023)", "https://www.ena.et/web/eng/w/eng_3685010"),
            ("Wikipedia: Spotted hyenas in Harar", "https://en.wikipedia.org/wiki/Spotted_hyenas_in_Harar"),
            ("Africanews: Feeding hyenas in Harar (2015)", "https://www.africanews.com/2015/12/21/ethiopiafeeding-hyenas-mouth-to-mouth/"),
        ],
        "photos": [
            ("City Gate, Harar Jugol (14464345823).jpg", "A gate in the Jugol wall", "Rod Waddington", "CC BY-SA 2.0"),
            ("DSC 0047 The interior of Harari house.jpg", "Carved niches inside a Harari house", "Naif Mohamed", "CC BY-SA 4.0", "traditions"),
            ("Spice Market, Harar Jugol (14449618904).jpg", "The spice market in Harar Jugol", "Rod Waddington", "CC BY-SA 2.0"),
            ("https://live.staticflickr.com/2300/2144297311_874d86d39a_b.jpg", "A gate of Harar, near where Shuwalid is celebrated", "A. Davey", "CC BY 2.0", "Shuwalid", "https://www.flickr.com/photos/40595948@N00/2144297311"),
            ("https://live.staticflickr.com/7573/28398246962_c6c61133c7_b.jpg", "Feeding the hyenas at night in Harar", "CMoravec", "CC BY 2.0", "The hyena men", "https://www.flickr.com/photos/21822583@N08/28398246962"),
        ],
        "places_title": "More from Harar",
        "places_intro": "Two traditions the city is known for, one sacred and one surprising.",
        "extra": [
            {"title": "Shuwalid", "body": (
                "Shuwalid is a three-day Harari festival that marks the end of six extra days of fasting kept "
                "after Ramadan. It is celebrated at the shrines of Aw Shulum Ahmed and Aw Akebara by the main "
                "gates of the walled city, with zikri songs and readings in Arabic and Harari and the beat of "
                "karabu drums. UNESCO inscribed it in 2023."
            )},
            {"title": "The hyena men", "body": (
                "Spotted hyenas have lived around Harar for at least five hundred years, cleaning the city of "
                "its organic waste. Since around the 1960s, a few families have fed them by hand after dark "
                "outside the walls. The hyena men give each animal a name and call it in to eat."
            )},
        ],
        "quiz": ("Whose walled city holds 82 mosques and 102 shrines?",
                 "Harar Jugol, home of the Harari, was listed as a World Heritage Site in 2006."),
    },
    {
        "name": "Gurage",
        "hook": "Enset farming and justice spoken under the Yejoka tree",
        "recognition": "",
        "summary": (
            "The Gurage live southwest of Addis Ababa and speak the Gurage languages, which belong to the "
            "Semitic branch."
        ),
        "traditions": (
            "Enset, often called false banana, is at the centre of Gurage farming and food. Farmers name many "
            "varieties and sort them by colour, size, value and use, and the enset a household grows is a "
            "marker of its wealth.\n\n"
            "Disputes are traditionally settled by councils of elders who meet under the Yejoka tree and judge "
            "by a customary law called Qicha.\n\n"
            "The Gurage round house, with its tall thatched roof, is one of the best known in Ethiopia. The walls "
            "are built from eucalyptus, which resists termites, so a house can stand for more than fifty years, "
            "and neighbours join in to build it."
        ),
        "sources": [
            ("Wondimu & Kebede (2022): Cultural, economic and symbolic value of the enset crop in Sebat-Bet Guraghe",
             "https://doi.org/10.1057/s41599-022-01179-4"),
            ("Bitew, Sewenet & Fentahun (2021): Yejoka Qicha system of the Gurage people",
             "https://doi.org/10.18584/iipj.2021.12.3.10969"),
            ("Naming of ensete varieties in Gurage", "https://doi.org/10.1075/impact.48.02men"),
            ("Montclair State University: Gurage house construction", "https://msuweb.montclair.edu/~lebelp/GurageHouseConstruction.pdf"),
        ],
        "photos": [
            ("Gurage women with Gurage attire.jpg", "Gurage women in traditional dress", "Unknown author", "CC0"),
            ("Traditional gurage house.jpg", "A traditional Gurage round house", "Vicente Martínez Castilblanques", "CC0", "traditions"),
        ],
        "quiz": ("Elders of which people settle disputes under the Yejoka tree?",
                 "The Gurage customary law, Qicha, is applied by elders meeting under the Yejoka tree."),
    },
    {
        "name": "Tigrayans",
        "hook": "Ashenda, the August festival of girls and women",
        "recognition": "",
        "summary": (
            "Tigrayans live in northern Ethiopia and speak Tigrinya, a Semitic language. Every August, girls "
            "and women fill the streets for Ashenda."
        ),
        "festivals": (
            "Ashenda follows Filseta, a fifteen-day fast in the Orthodox Christian calendar. It takes its name "
            "from a tall grass that girls tie around their dresses. Groups of girls in white cotton dresses go "
            "from door to door singing and receive gifts.\n\n"
            "Rooted in the tradition of honouring the Virgin Mary, Ashenda has grown into a wider cultural "
            "celebration across faiths. Neighbouring communities hold related festivals under other names, "
            "such as Shadey in Wollo."
        ),
        "sources": [
            ("ENA: Ashenda, Shadey, Ashendye, Solel (2025)", "https://www.ena.et/web/eng/w/eng_7180572"),
            ("Africanews: Tigray women celebrate Ashenda (2023)", "https://www.africanews.com/2023/08/25/ethiopia-tigray-women-celebrate-ashenda-festival-after-war-hiatus/"),
            ("Wikipedia: Ashenda", "https://en.wikipedia.org/wiki/Ashenda"),
            ("UNESCO World Heritage: Aksum", "https://whc.unesco.org/en/list/15"),
            ("UNESCO: Aksum obelisk reinstallation", "https://whc.unesco.org/en/soc/1163"),
            ("Lonely Planet: Debre Damo", "https://www.lonelyplanet.com/points-of-interest/debre-damo/1425204"),
            ("The Met: Rock-hewn churches of Tigray", "https://www.metmuseum.org/perspectives/tigray"),
            ("Wikipedia: Abuna Yemata Guh", "https://en.wikipedia.org/wiki/Abuna_Yemata_Guh"),
            ("Oman Observer: King Negash and the Al Nejashi Mosque", "https://www.omanobserver.om/article/28253/Features/the-untold-story-of-king-negash-and-the-al-nejashi-mosque"),
            ("University of Warsaw: NeGaSh Project", "https://archeo-orient.idub.uw.edu.pl/en/negash-project/"),
        ],
        "photos": [
            ("Ashenda Group (35136520136).jpg", "Girls celebrating Ashenda in Tigray", "Rod Waddington", "CC BY-SA 2.0"),
            ("Ashenda 2018 at Balloni Stadium Mekelle.jpg", "Girls dancing at Ashenda in Mekelle, 2018", "Tesfawel", "CC BY-SA 4.0", "festivals"),
            ("https://live.staticflickr.com/7539/15256125303_12f2303cf1_b.jpg", "Eating tihlo in Tigray", "Rod Waddington", "CC BY-SA 2.0", "food", "https://www.flickr.com/photos/64607715@N05/15256125303"),
            ("NegashMosque.jpg", "The Al-Nejashi mosque at Negash", "Evan Williams", "CC BY-SA 4.0", "Negash"),
            ("Aksum, stele 2 (stele di roma) 07.jpg", "Stele 2 at Aksum", "Sailko", "CC BY 3.0", "Aksum"),
            ("ET Tigray asv2018-01 img26 Debre Damo Monastery.jpg", "Debre Damo monastery on its flat-topped mountain", "A. Savin", "FAL", "Debre Damo"),
            ("Abuna Yemata Guh Mural.jpg", "Wall painting inside Abuna Yemata Guh", "Mark Fischer", "CC BY-SA 2.0", "Gheralta"),
        ],
        "places_title": "Historic places of Tigray",
        "places_intro": (
            "Ancient Aksum, early Christian monasteries and churches, and the town that sheltered the first "
            "Muslims to come to Africa."
        ),
        "extra": [
            {"title": "Aksum", "body": (
                "Aksum was the capital of the ancient Aksumite kingdom on the Tigray plateau. Its ruins, from "
                "the 1st to the 13th century, include monolithic obelisks, giant stelae, royal tombs and the "
                "remains of palaces. Long after Aksum's political power declined in the 10th century, Ethiopian "
                "emperors still came here to be crowned. One of its great stelae, taken to Rome in the 20th "
                "century, came back in 2005."
            )},
            {"title": "Debre Damo", "body": (
                "The monastery of Debre Damo sits on top of a flat-topped mountain with sheer sides. The only way "
                "up is a climb of about fifteen metres with a leather rope, while a monk at the top holds a second "
                "safety line. It was founded by Abuna Aregawi, one of the Nine Saints, its church is among the "
                "oldest standing in Ethiopia, and it keeps some of the country's oldest illuminated manuscripts."
            )},
            {"title": "Gheralta", "body": (
                "The Gheralta mountains hold more than 120 rock-hewn and built churches, cut into the sandstone "
                "since Christianity reached the region in the 4th century. Many are reached only by steep paths "
                "or sheer cliffs. To enter Abuna Yemata Guh, priests and visitors climb a vertical rock face on "
                "carved hand and foot holds and then cross a narrow ledge above a drop of about 300 metres. "
                "Inside, the walls are covered with paintings."
            )},
            {"title": "Negash", "body": (
                "Around 615, a group of companions of the Prophet Muhammad fled persecution in Mecca and found "
                "refuge in the Aksumite kingdom, whose king, remembered in Arabic as al-Najashi, welcomed them. "
                "They settled at Negash. Its Al-Nejashi mosque is regarded as the first mosque in Africa, and "
                "tradition holds that companions of the Prophet are buried there. The story is remembered as a "
                "lasting symbol of Christians and Muslims living side by side."
            )},
        ],
        "quiz": ("During which people's August festival do girls tie a tall grass around their dresses?",
                 "Ashenda is named after that grass and is celebrated across Tigray."),
    },
    {
        "name": "Afar",
        "hook": "Dagu, a news network that travels by word of mouth",
        "recognition": "",
        "summary": (
            "The Afar are the largest pastoral society in East Africa, living across Ethiopia, Eritrea and "
            "Djibouti. They speak Afar, a Cushitic language."
        ),
        "traditions": (
            "Dagu is the Afar way of sharing news. When two people meet on the trail, they exchange detailed "
            "reports on water holes, grazing and dangers ahead, in a set pattern of questions and short "
            "replies, and carry the news on to the next person they meet.\n\n"
            "Every adult Afar is expected to take part, and accuracy matters: details are passed on exactly "
            "from person to person, so news can travel long distances by word of mouth."
        ),
        "sources": [
            ("Jemal Mohammed: Dagu, its nature, attributes and reporting praxis", "https://ajol.info/index.php/ejlcc/article/view/280420"),
            ("National Geographic, Out of Eden Walk: Bush RSS Feed", "https://education.nationalgeographic.org/resource/bush-rss-feed/"),
            ("National Geographic: The salt and the Earth", "https://www.nationalgeographic.com/magazine/2012/01/africas-afar-depression"),
            ("Al Jazeera: Camel caravans of the Ethiopian salt mines", "https://www.aljazeera.com/gallery/2016/1/13/endangered-camel-caravans-of-the-ethiopian-salt-mines"),
            ("VOA: Ethiopia's salt trade in the Danakil", "https://www.voanews.com/a/ethiopia-salt-trade-danakil-depression-afar-mining-extraction-industry/1662972.html"),
        ],
        "photos": [
            ("ET Afar asv2018-01 img06 Lake Karum area.jpg", "A camel caravan leaving the salt works at Lake Karum", "A. Savin", "FAL"),
            ("https://live.staticflickr.com/5564/14739997558_685ee12f3c_b.jpg", "Salt blocks packed for the caravan", "kakna's world", "CC BY-SA 2.0", "Lake Asale", "https://www.flickr.com/photos/23492819@N08/14739997558"),
            ("https://live.staticflickr.com/5566/14739931679_4af2bdd60f_b.jpg", "A caravan crossing the salt flats", "kakna's world", "CC BY-SA 2.0", "Berahile", "https://www.flickr.com/photos/23492819@N08/14739931679"),
            ("Traditional house in Afar, Ethiopia.jpg", "A traditional Afar house", "Mintsnot", "CC BY-SA 4.0", "farming"),
        ],
        "places_title": "The salt road",
        "places_intro": "For centuries Afar miners and caravans have carried salt from the desert floor to the highlands.",
        "extra": [
            {"title": "Lake Asale", "body": (
                "On the dry bed of Lake Asale, more than a hundred metres below sea level, Afar miners break "
                "the salt crust by hand and shape it into blocks of a set size. These blocks, called amole, "
                "were once used across Ethiopia as money."
            )},
            {"title": "Berahile", "body": (
                "Camels and donkeys carry the blocks on a journey of about two days to the market town of "
                "Berahile, where each load is traded and taxed. From there, trucks take the salt to the rest "
                "of the country."
            )},
        ],
        "quiz": ("Which people share news through Dagu, exchanging detailed reports whenever they meet?",
                 "Dagu is the Afar word-of-mouth news network."),
    },
]


# ---------------------------------------------------------------------------
# Additional sections for the first nine cultures (food, crafts, farming...)
# ---------------------------------------------------------------------------

MORE = {
    "Oromo": {
        "food": (
            "Coffee sits at the centre of Oromo social life. In buna qalaa, “slaughtered coffee”, dried "
            "coffee cherries are cooked whole in butter and shared with neighbours as a sign of hospitality. "
            "It accompanies Oromo rituals, including Gadaa ceremonies. A common blessing wishes people coffee "
            "and peace together."
        ),
        "sources": [
            ("Google Arts & Culture, Visit Oromia: Buna Qalaa", "https://artsandculture.google.com/story/YQUxjlTwmrIbfA"),
            ("Buna Qalaa ritual and coffee ceremony among Ilu Abbabor Oromo", "https://reference-global.com/article/10.0000/s-j-issr.854"),
        ],
        "photos": [
            ("https://live.staticflickr.com/3774/11363573376_8a125f4dd8_b.jpg", "Roasting coffee for a coffee ceremony", "David Stanley", "CC BY 2.0", "food", "https://www.flickr.com/photos/79721788@N00/11363573376"),
        ],
    },
    "Sidama": {
        "farming": (
            "The Sidama highlands are one of the coffee areas known around the world, together with "
            "neighbouring Gedeo and Guji. Enset is grown alongside coffee and is the base of dishes such "
            "as buurisame."
        ),
        "sources": [
            ("Rift Valley Institute: Coffee in Sidama, Gedeo and Guji (2026)", "https://riftvalley.net/wp-content/uploads/2026/09/RVI-20260904_PEA-Coffee_SidamaGedeoGuji.pdf"),
        ],
        "photos": [
            ("https://live.staticflickr.com/8338/8242931437_29c178181d_b.jpg", "A farmer growing enset with cabbage in Sidama", "ILRI", "CC BY-NC-SA 2.0", "farming", "https://www.flickr.com/photos/7155605@N03/8242931437"),
        ],
    },
    "Gurage": {
        "food": (
            "Kitfo, finely chopped beef seasoned with spiced butter, comes from Gurage cuisine. Traditionally "
            "it is eaten with kocho, a thick flatbread made from fermented enset, alongside ayibe cheese and "
            "gomen, chopped collard greens. A hot drink called bulla is also made from enset."
        ),
        "festivals": (
            "Meskel is the great Gurage homecoming. People who live and work in the cities travel back to "
            "their villages, bring new clothes for their parents and relatives, and often an ox or a goat for "
            "the family. Kitfo is at the heart of the Meskel feast."
        ),
        "sources": [
            ("The Reporter: Kitfo central to Meskel celebrations", "https://www.thereporterethiopia.com/26609/"),
            ("Wikipedia: Kitfo", "https://en.wikipedia.org/wiki/Kitfo"),
        ],
        "photos": [
            ("Kitfo, Ayib and Injera.jpg", "Kitfo served with ayibe and injera", "Lelaw Wondimu", "CC BY-SA 4.0", "food"),
        ],
    },
    "Tigrayans": {
        "food": (
            "Tihlo comes from Agame in eastern Tigray. Barley is roasted, ground and kneaded into a dough, "
            "which is pinched into small balls and laid around a bowl of spicy meat stew. Each ball is "
            "speared with a long two-pronged fork and dipped into the stew. It is served at holidays and "
            "community gatherings."
        ),
        "sources": [
            ("Wikipedia: Tihlo", "https://en.wikipedia.org/wiki/Tihlo"),
            ("allAfrica: Tihlo, a dish that links cultural heritage (2025)", "https://allafrica.com/stories/202509040489.html"),
        ],
    },
    "Harari": {
        "clothing": (
            "Harari women are known for finely coiled grass baskets in bright patterns. Basketry is a respected "
            "women's craft, and a traditional bride brings a whole set of baskets to her marriage, each made "
            "for a particular use. Women's weaving guilds in Harar keep the craft alive."
        ),
        "sources": [
            ("Kyoto University: Harari basketry and women's craft guilds", "https://repository.kulib.kyoto-u.ac.jp/server/api/core/bitstreams/8060c667-e297-4e5b-9fea-8da974cb0fca/content"),
            ("Brooklyn College Archives: Harari baskets", "https://bcarchives1.omeka.net/items/show/50"),
        ],
        "photos": [
            ("Baskets of the Harari people.jpg", "Harari baskets", "Imagesdumonde", "CC BY-SA 4.0", "clothing"),
        ],
    },
    "Afar": {
        "farming": (
            "The Afar are pastoralists who move with their camels, goats and cattle in search of rain and "
            "grazing. Milk is a staple food, and selling camel milk was traditionally uncommon. Many families "
            "live in the daboyta, a round house of woven mats over a frame of bent poles that can be taken "
            "down and carried when the herds move."
        ),
        "sources": [
            ("Gebremichael et al. (2019): Camel milk production in Afar", "https://doi.org/10.1186/s13570-019-0147-7"),
            ("Chocian (2017): Afar nomadic architecture, TU Wien", "https://repositum.tuwien.at/bitstream/20.500.12708/5313/2/Chocian%20Emilia%20-%202017%20-%20Wherever%20it%20rains%20we%20go%20there%20Afar%20nomadic%20architecture...pdf"),
        ],
    },
    "Gedeo": {
        "food": (
            "Gedeo land is the home of Yirgacheffe coffee, named after one of its districts and known to "
            "coffee drinkers around the world. For the Gedeo, coffee is a cultural crop as well as a source "
            "of income."
        ),
        "sources": [
            ("Wolde et al. (2017): Coffee farming in Gedeo Zone", "https://core.ac.uk/download/234657589.pdf"),
        ],
    },
}


# ---------------------------------------------------------------------------
# Four more featured cultures
# ---------------------------------------------------------------------------

FEATURED += [
    {
        "name": "Amhara",
        "hook": "Castles of Gondar, the springs of Gojjam and the songs of Wollo",
        "recognition": "Fasil Ghebbi, UNESCO World Heritage, 1979",
        "summary": (
            "The Amhara live mainly in the northwestern highlands and speak Amharic, a Semitic language and "
            "one of Ethiopia's federal working languages. Their homeland covers historic provinces with very "
            "different characters, among them Gondar, Gojjam and Wollo."
        ),
        "music": (
            "Eskista, “dancing shoulders”, is the Amhara dance known across Ethiopia. Men, women and "
            "children roll and bounce the shoulders and tilt the chest while the feet stay almost still.\n\n"
            "Amhara songs are built on qenet, four pentatonic scales called tizita, bati, ambassel and "
            "anchihoye. Tizita means memory or longing, and songs in that scale have become a genre of their "
            "own, often compared to the blues. Village musicians called azmari kept this music alive."
        ),
        "food": (
            "Injera, a large sourdough flatbread made from fermented teff flour, is the base of most meals. "
            "Stews called wot are served on top, among them doro wot, a chicken stew served with hard-boiled "
            "eggs. People tear off pieces of injera with the right hand to scoop up the food."
        ),
        "farming": (
            "Most Amhara are highland farmers. Teff, the tiny grain behind injera, is grown on the plateaus "
            "and harvested by hand."
        ),
        "clothing": (
            "Women wear the habesha kemis, a long white cotton dress with a coloured woven border near the "
            "hem. Men and women both wear the netela, a light cotton shawl, and the way it is draped changes "
            "with the occasion, from everyday wear to celebrations and mourning. These white cotton clothes "
            "are worn by Christian and Muslim women alike."
        ),
        "festivals": (
            "Timket, the Epiphany, is celebrated on 19 and 20 January. On the eve, called Ketera, processions "
            "carry the church tabots to a river or pool, with singing and dancing through the night. In Gondar "
            "the celebration gathers at the bath of Emperor Fasilides.\n\n"
            "Meskel, in late September, marks the finding of the True Cross. On its eve a great bonfire, "
            "the Demera, is lit, and the next morning people mark a cross on their foreheads with its ash."
        ),
        "places_title": "Gondar, Gojjam and Wollo",
        "places_intro": (
            "These are historic provinces of the Amhara homeland, not separate peoples. Each has its own "
            "landscape, history and character. Wollo is shared with many Oromo, and Christians and Muslims "
            "have long lived there side by side."
        ),
        "extra": [
            {"title": "Gondar", "body": (
                "Ethiopian rulers once moved their royal camps from place to place. Emperor Fasilides made "
                "Gondar a permanent capital in 1636, and his successors kept building. The royal compound, "
                "Fasil Ghebbi, is enclosed by a 900-metre wall with about twenty palaces and royal buildings "
                "and thirty churches. It remained the seat of government until 1864, and painting, "
                "literature, crafts and music flourished there."
            )},
            {"title": "Gojjam", "body": (
                "Gojjam lies south of Lake Tana, Ethiopia's largest lake. Its highlands hold Gish Abay, the "
                "spring honoured as the source of the Abay, the Blue Nile, and long linked in tradition with "
                "the Gihon, the river of Paradise. Below the lake the river drops over Tis Abay, “great "
                "smoke”, named for the mist the falls throw up."
            )},
            {"title": "Wollo", "body": (
                "Wollo was long a centre of both Christian and Islamic learning. It is home to Lalibela, whose "
                "churches were carved out of the rock itself. Two of the four qenet scales carry Wollo names: "
                "bati after a town, and ambassel after the old heart of the historic Bete Amhara."
            )},
        ],
        "sources": [
            ("UNESCO World Heritage: Fasil Ghebbi, Gondar Region", "https://whc.unesco.org/en/list/19"),
            ("UNESCO: Gondar palaces and castles campaign", "https://whc.unesco.org/en/activities/156"),
            ("UNESCO: Celebration of Timket, nomination letter", "https://ich.unesco.org/doc/src/41358.pdf"),
            ("UNESCO: Commemoration feast of the finding of the True Holy Cross", "https://ich.unesco.org/en/RL/commemoration-feast-of-the-finding-of-the-true-holy-cross-of-christ-00858"),
            ("Wikipedia: Eskista", "https://en.wikipedia.org/wiki/Eskista"),
            ("eHRAF: Culture summary, Amhara", "https://ehrafworldcultures.yale.edu/cultures/mp05/summary"),
            ("Wikibooks: Culture of Ethiopia, clothing", "https://en.wikibooks.org/wiki/World_Cultures/Culture_in_Africa/Culture_of_Ethiopia"),
            ("Wikipedia: Qenet", "https://en.wikipedia.org/wiki/Qenet"),
            ("Wikipedia: Tizita", "https://en.wikipedia.org/wiki/Tizita"),
            ("Oestigaard & Gedef: Gish Abay, the source of the Blue Nile", "https://www.witpress.com/Secure/elibrary/papers/WS11/WS11003FU1.pdf"),
            ("Wikipedia: Bete Amhara", "https://en.wikipedia.org/wiki/Bete_Amhara"),
        ],
        "photos": [
            ("ET Gondar asv2018-02 img18 Fasil Ghebbi.jpg", "Fasil Ghebbi, the royal compound in Gondar", "A. Savin", "FAL"),
            ("The Precincts Of Emperor Fasilides Bath (2426385315).jpg", "The bath of Emperor Fasilides in Gondar, where Timket is celebrated", "A. Davey", "CC BY 2.0", "Gondar"),
            ("ET Bahir Dar asv2018-02 img17 Tis Issat.jpg", "Tis Abay, the Blue Nile Falls", "A. Savin", "FAL", "Gojjam"),
            ("Bete Giyorgis 01.jpg", "Bete Giyorgis, a church carved from the rock in Lalibela", "Bernard Gagnon", "CC BY-SA 3.0", "Wollo"),
            ("Azmari in a tejbeit.jpg", "An azmari playing in a tej house", "meg and rahul", "CC BY 2.0", "music"),
            ("Ready to be served, fresh Injera.JPG", "Fresh injera", "PhoTom", "CC BY-SA 4.0", "food"),
            ("Demera bonfire.jpg", "The Demera bonfire on the eve of Meskel", "Redietmd", "CC BY-SA 4.0", "festivals"),
            ("The Teff Harvest, Northern Ethiopia (3131617016).jpg", "Harvesting teff in the northern highlands", "A. Davey", "CC BY 2.0", "farming"),
            ("Habesha Dress.jpg", "A habesha kemis with a woven tibeb border", "Alexamanuel9", "CC BY-SA 4.0", "clothing"),
        ],
        "quiz": ("Eskista, the “dancing shoulders”, began among which people?",
                 "Eskista is the Amhara shoulder dance, now performed across Ethiopia."),
    },
    {
        "name": "Hamar",
        "hook": "Bull jumping, ochre-red hair and the markets of the lower Omo",
        "recognition": "",
        "summary": (
            "The Hamar, also written Hamer, live in the lower Omo Valley of southwestern Ethiopia and speak "
            "Hamer, an Omotic language shared with their Banna neighbours. Weekly markets at Turmi and Dimeka "
            "bring people together from across the area."
        ),
        "traditions": (
            "The best-known Hamar ceremony is ukuli, bull jumping, which marks a young man's passage into "
            "adulthood. He runs across the backs of a line of cattle several times while relatives and guests "
            "who have gathered for the occasion look on."
        ),
        "music": (
            "Evangadi is the Hamar night dance, a courtship dance for young people that begins in the evening. "
            "It often follows a bull jumping ceremony and can go on through the night."
        ),
        "farming": (
            "The Hamar are semi-pastoralists. Cattle are highly valued, and families also grow sorghum, which "
            "is kept in round storage baskets raised off the ground."
        ),
        "clothing": (
            "Women coat their braided hair with red ochre and fat and wear goatskin dresses decorated with "
            "cowrie shells and beads. Men shape their hair with coloured clay."
        ),
        "sources": [
            ("Wikipedia: Hamar people", "https://en.wikipedia.org/wiki/Hamar_people"),
            ("The Digging Stick (2015): The Hamer and the bull jumping ceremony", "https://www.repository.up.ac.za/handle/2263/49371"),
            ("University of Missouri: Hamar culture summary", "https://dice.missouri.edu/assets/docs/afro-asiatic/Hamar.pdf"),
            ("Rainbow Tours: Hamar bull jumping and Evangadi", "https://www.rainbowtours.co.uk/ethiopia/experiences/turmi-region-hamar-bulljumping-event"),
        ],
        "photos": [
            ("Hamer Women, Ethiopia (15022363689).jpg", "Hamar women", "Rod Waddington", "CC BY-SA 2.0"),
            ("Hamer Trader, Ethiopia (15044746559).jpg", "A Hamar trader at the Dimeka market", "Rod Waddington", "CC BY-SA 2.0"),
            ("Hamer Woman, Turmi (6193932573).jpg", "A Hamar woman with ochre-coated hair, Turmi", "Rod Waddington", "CC BY-SA 2.0", "clothing"),
            ("Cattle Lined Up (11747495164).jpg", "Cattle lined up for a bull jumping ceremony", "David Stanley", "CC BY 2.0", "traditions"),
        ],
        "quiz": ("Ukuli, bull jumping, is a coming-of-age ceremony of which people?",
                 "Among the Hamar, a young man runs across the backs of cattle to become an adult."),
    },
    {
        "name": "Anuak",
        "hook": "People of the river, farming and fishing along the Baro",
        "recognition": "",
        "summary": (
            "The Anywaa, also known as Anuak, live in the lowlands of Gambela in western Ethiopia and across "
            "the border in South Sudan. They speak Dha-Anywaa, a Nilotic language."
        ),
        "farming": (
            "Anywaa life follows the rivers, among them the Baro, Gilo and Akobo. Families farm the fertile "
            "riverbanks, keep a few cattle, sheep or goats, and fish, often setting up small temporary villages "
            "at good fishing places. Sorghum, fish and fowl are everyday food."
        ),
        "traditions": (
            "Villages are self-governing and led by headmen, who can be removed if they rule badly or act like "
            "dictators. Family and village disputes are settled within the community."
        ),
        "sources": [
            ("Kurimoto (1996): People of the River, subsistence economy of the Anywaa", "https://doi.org/10.15021/00002961"),
            ("Cultural Survival: The Anuak", "https://www.culturalsurvival.org/publications/cultural-survival-quarterly/anuak-threatened-culture"),
        ],
        "photos": [
            ("Anuak Tribe (12099793256).jpg", "Anywaa people at Dimma", "Rod Waddington", "CC BY-SA 2.0"),
            ("https://live.staticflickr.com/2883/11875693354_4d1562d715_b.jpg", "Crossing the Baro River", "Richard Bangs", "CC BY-SA 2.0", "farming", "https://www.flickr.com/photos/76524361@N00/11875693354"),
        ],
        "quiz": ("Which Gambela people are known as “people of the river”, farming and fishing along the Baro?",
                 "The Anywaa (Anuak) farm and fish along the rivers of Gambela."),
    },
    {
        "name": "Nuer",
        "hook": "A way of life built around cattle",
        "recognition": "",
        "summary": (
            "The Nuer, who call themselves Naath and their language Thok Naath, live in Gambela and in South "
            "Sudan. They speak a Nilotic language."
        ),
        "farming": (
            "The Nuer are agropastoralists: they grow crops and raise cattle, and cattle shape their whole way "
            "of life. In seasons of heavy rain or scarce grazing, families move with their herds to keep the "
            "cattle healthy."
        ),
        "traditions": (
            "Wealth is counted in cattle. When a couple marries, the husband's family gives cattle to the "
            "wife's family as bridewealth, and many relationships between families are tied together through "
            "these exchanges."
        ),
        "sources": [
            ("Wikipedia: Nuer people", "https://en.wikipedia.org/wiki/Nuer_people"),
            ("EBSCO Research Starters: Nuer people", "https://ebsco.com/research-starters/ethnic-and-cultural-studies/nuer-people"),
            ("SAGE Encyclopedia of African Religion: Nuer", "https://sk.sagepub.com/ency/edvol/embed/africanreligion/chpt/nuer"),
        ],
        "photos": [
            ("https://live.staticflickr.com/8480/8204614353_6d725fcb60_b.jpg", "A Nuer settlement on the Baro River", "UNICEF Ethiopia", "CC BY-NC-ND 2.0", "", "https://www.flickr.com/photos/86783452@N02/8204614353"),
        ],
        "quiz": ("Which people call themselves Naath?",
                 "Naath is the name the Nuer use for themselves."),
    },
]
