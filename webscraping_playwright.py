from playwright.sync_api import sync_playwright


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto('https://www.amazon.in/gp/bestsellers/?ref_=nav_em_cs_bestsellers_0_1_1_2')

        title = page.title()
        print(title)
    
        page.wait_for_selector('.p13n-sc-uncoverable-faceout')
        products = page.query_selector_all('.p13n-sc-uncoverable-faceout')

        # print("="*80)
        # print("Extracted Products: ",products)
        # print("="*80)

        for index, product in enumerate(products, start=1):
            # Print the entire raw text of the card
            full_text = product.inner_text().strip().replace('\n', ' | ')
            
            # Or extract specific child elements (e.g., title link)
            title_el = product.query_selector('a span')
            title_text = title_el.inner_text() if title_el else "N/A"

            # print(f"[{index}] {title_text}")
            print(f"    Raw details: {full_text}")

        browser.close()

if __name__=="__main__":
    main()
