from playwright.sync_api import sync_playwright

URL_AUDIT = "https://www.datos.gov.co/Organismos-de-Control/Hallazgos-Determinados-Auditor-as-Vigencias-2019-2/6bdi-izzx/about_data"



with sync_playwright() as p:
 # open windows

    try:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(URL_AUDIT)
        # Navigation process
        # Hold on
        # forge-button.export-button
        button_export = page.locator('[data-testid="export-data-button"]')

        # This help me to identify how many element exits
        button_export.wait_for(state='visible', timeout=5000)
        button_export.click()

        # Contenedor global de modales forge-dialog[open]
        modal_menu = page.locator('forge-dialog[open]')
        modal_menu.wait_for( state= 'attached', timeout=10000 )

        # Download process

        with page.expect_download() as download_info:
            button_modal_export = page.locator('[data-testid="export-download-button"]')
            button_modal_export.wait_for(state='visible', timeout=2000)
            print(button_modal_export)
            button_modal_export.click()
            download = download_info.value

        # Save in laptop or pc

        file_path = r"C:\Users\santi\Documents\PROGRAMING\PYTHON\ANALITIC_PROJECT\Analysis_CDB_Audit_Findings_1920\Analysis-CDB-Audit-Findings-19-20\docs\audit_dian.csv"
        download.save_as(file_path)
        print("The file has been save in: ", file_path)




        browser.close()

    except Exception as error:
        print("There was an issue in the download process: ", error)