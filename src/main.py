import pandas as pd
from openpyxl import load_workbook
from playwright.sync_api import sync_playwright

dados = {
    "First Name": ["João", "Maria", "Pedro"],
    "Last Name": ["Silva", "Souza", "Santos"],
    "Email": [
        "joao@email.com",
        "maria@email.com",
        "pedro@email.com"
    ],
    "Gender": ["Male", "Female", "Male"],
    "Mobile": ["11999999999", "11988888888", "11977777777"],
    "Date of Birth": ["15 May 2003", "20 March 2002", "10 January 2004"],
    "Subjects": ["Maths", "English", "Physics"],
    "Hobbies": ["Sports", "Reading", "Music"],
    "Current Address": [
        "São Paulo, SP",
        "Campinas, SP",
        "Santos, SP"
    ],
    "State": ["NCR", "Uttar Pradesh", "Haryana"],
    "City": ["Delhi", "Agra", "Karnal"]
}

df = pd.DataFrame(dados)

wb = load_workbook("data/input/cadastros.xlsx")
wl = wb.active

with sync_playwright() as p:
    
    navegador = p.chromium.launch(headless=False)
    pagina = navegador.new_page()
    pagina.goto("https://demoqa.com/automation-practice-form")

    for linha in wl.iter_rows(min_row=2, values_only=True):
        First_Name=linha[0]
        Last_Name=linha[1]
        Email=linha[2]
        Gender=linha[3]
        Mobile=linha[4]
        Date_of_Birth=linha[5]
        Subjects=linha[6]
        Hobbies=linha[7]
        Current_Address=linha[8]
        State=linha[9]
        City=linha[10]

        localizar_first_n = pagina.get_by_placeholder("First Name").fill(First_Name)
        localizar_last_n = pagina.get_by_placeholder("Last Name").fill(Last_Name)
        localizar_email = pagina.get_by_placeholder("name@example.com").fill(Email)
        localizar_gender = pagina.get_by_text(Gender, exact=True).click()
        localizar_mobile = pagina.locator("#userNumber").fill(Mobile)
        
        localizar_date = pagina.locator("#dateOfBirthInput")
        localizar_date.click()

        pagina.keyboard.press("Control+A")
        localizar_date.fill(str(Date_of_Birth))
        localizar_date.press("Enter")

        localizar_subjects = pagina.locator("#subjectsInput")
        localizar_subjects.fill(str(Subjects))
        pagina.locator(".subjects-auto-complete__option", has_text=str(Subjects)).first.click(force=True)

        localizar_hobbies = pagina.get_by_text(Hobbies, exact=True).click()
        localizar_CurrentAddress = pagina.get_by_placeholder("Current Address").fill(Current_Address)

        state_val = str(State).strip()
        city_val = str(City).strip()

        state_box = pagina.locator("#state")
        state_box.scroll_into_view_if_needed()
        state_box.click()

        state_option =  pagina.locator("[class$='-option']", has_text=state_val).first
        state_option.wait_for(state="visible")
        state_option.click()

        city_box = pagina.locator("#city")
        city_box.scroll_into_view_if_needed()
        city_box.click()

        city_option = pagina.locator("[class$='-option']", has_text=city_val).first
        city_option.wait_for(state="visible")
        city_option.click()

        localizar_btn = pagina.locator("#submit")
        localizar_btn.click()
        
    input("Clique Enter Para Sair!")
    navegador.close()
