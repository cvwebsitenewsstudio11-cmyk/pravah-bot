"""न्यूज़ फ़ीड की सूची: (स्रोत का नाम, RSS पता)।
एक ही अख़बार की कई फ़ीड का नाम एक रखें, ताकि वह एक ही स्रोत गिना जाए।
`python bot.py --check-feeds` से पता चलेगा कि कौन-सी चल रही हैं।"""

FEEDS = [
    # हिंदी
    ("NDTV", "https://feeds.feedburner.com/ndtvkhabar-latest"),
    ("Amar Ujala", "https://www.amarujala.com/rss/india-news.xml"),
    ("Amar Ujala", "https://www.amarujala.com/rss/technology.xml"),
    ("Jagran", "https://www.jagran.com/rss/news-national.xml"),
    ("Hindustan", "https://feed.livehindustan.com/rss/3127"),
    ("Navbharat Times", "https://navbharattimes.indiatimes.com/rssfeedsdefault.cms"),
    ("ABP", "https://www.abplive.com/news/india/feed"),
    ("TV9", "https://www.tv9hindi.com/feed"),
    ("India TV", "https://www.indiatv.in/rssnews/topstory.xml"),
    ("Zee News", "https://zeenews.india.com/hindi/india.xml"),
    ("News18", "https://hindi.news18.com/rss/khabar/nation/nation.xml"),
    ("OneIndia", "https://hindi.oneindia.com/rss/feeds/hindi-news-fb.xml"),
    # भारत (English)
    ("The Hindu", "https://www.thehindu.com/news/national/feeder/default.rss"),
    ("The Hindu", "https://www.thehindu.com/sci-tech/science/feeder/default.rss"),
    ("Indian Express", "https://indianexpress.com/section/india/feed/"),
    ("Indian Express", "https://indianexpress.com/section/technology/feed/"),
    ("Times of India", "https://timesofindia.indiatimes.com/rssfeedstopstories.cms"),
    ("Times of India", "https://timesofindia.indiatimes.com/rssfeeds/-2128672765.cms"),
    ("Hindustan Times", "https://www.hindustantimes.com/feeds/rss/india-news/rssfeed.xml"),
    ("NDTV", "https://feeds.feedburner.com/ndtvnews-top-stories"),
    ("India Today", "https://www.indiatoday.in/rss/1206578"),
    ("News18", "https://www.news18.com/commonfeeds/v1/eng/rss/india.xml"),
    ("Mint", "https://www.livemint.com/rss/news"),
    ("Economic Times", "https://economictimes.indiatimes.com/rssfeedstopstories.cms"),
    ("Business Standard", "https://www.business-standard.com/rss/latest.rss"),
    ("Deccan Herald", "https://www.deccanherald.com/feed"),
    ("New Indian Express", "https://www.newindianexpress.com/feed"),
    ("Scroll", "https://scroll.in/feed"),
    ("The Print", "https://theprint.in/feed/"),
    ("PIB", "https://pib.gov.in/RssMain.aspx?ModId=6&Lang=1&Regid=3"),
    ("Down To Earth", "https://www.downtoearth.org.in/feed"),
    # दुनिया, विज्ञान, टेक, खेल
    ("The Guardian", "https://www.theguardian.com/science/rss"),
    ("ESPNcricinfo", "https://www.espncricinfo.com/rss/content/story/feeds/0.xml"),
    # अच्छी और ट्रेंडिंग खबरें
    ("The Better India", "https://hindi.thebetterindia.com/feed"),
    ("The Better India", "https://thebetterindia.com/feed"),
    ("Gadgets360", "https://www.gadgets360.com/rss/news"),
    ("India Today", "https://www.indiatoday.in/rss/1206550"),
    ("NDTV", "https://feeds.feedburner.com/ndtvsports-latest"),
    ("Times of India", "https://timesofindia.indiatimes.com/rssfeeds/4719148.cms"),
]
