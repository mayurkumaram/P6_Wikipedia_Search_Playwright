from pages.feature_page import FeaturePage

def test_p6_wikipedia_search_playwright(page):
    feature = FeaturePage(page)
    feature.open('https://www.wikipedia.org')
    feature.search('playwright automation')
    feature.submit_search()
    feature.wait_for_results()
    feature.screenshot('result.png')