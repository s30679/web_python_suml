import streamlit as st

pytania_do_quizu = [
    ("Ju 87 był niemieckim bombowcem nurkującym.", "Prawda"),
    ("Bf 109 był niemieckim samolotem myśliwskim.", "Prawda"),
    ("Me 262 był napędzany silnikiem śmigłowym.", "Fałsz"),
    ("Ju 87 był znany pod nazwą Stuka.", "Prawda"),
    ("Me 262 był jednym z pierwszych operacyjnych myśliwców odrzutowych na świecie.", "Prawda"),
    ("Bf 109 był używany przez niemieckie lotnictwo podczas II wojny światowej.", "Prawda"),
    ("Ju 87 był przede wszystkim samolotem transportowym.", "Fałsz"),
    ("Me 262 pojawił się w końcowym okresie II wojny światowej.", "Prawda"),
    ("Bf 109 był samolotem produkowanym przez Wielką Brytanię.", "Fałsz"),
    ("Ju 87, Me 262 i Bf 109 były niemieckimi konstrukcjami lotniczymi.", "Prawda"),
]
produkty_sklep={
    "Chleb": 5.50,
    "Bułki": 0.80,
    "Masło": 7.50,
    "Mleko": 4.00,
    "Ser żółty": 9.00,
    "Twaróg": 5.50,
    "Jogurt naturalny": 2.50,
    "Śmietana": 3.50,
    "Jajka": 12.00,
    "Szynka": 8.00,
    "Kiełbasa": 14.00,
    "Pierś z kurczaka": 22.00,
    "Wołowina": 45.00,
    "Ryż": 6.00,
    "Makaron": 5.00,
    "Mąka": 4.00,
    "Cukier": 4.50,
    "Sól": 2.00,
    "Olej rzepakowy": 9.00,
    "Oliwa z oliwek": 35.00,
    "Ziemniaki": 3.00,
    "Marchew": 3.50,
    "Pomidory": 10.00,
    "Ogórki": 8.00,
    "Papryka": 12.00,
    "Cebula": 3.50,
    "Czosnek": 2.50,
    "Sałata": 4.50,
    "Jabłka": 4.00,
    "Banany": 6.00,
    "Pomarańcze": 7.00,
    "Truskawki": 15.00,
    "Winogrona": 13.00,
    "Czekolada": 5.50,
    "Herbatniki": 4.00,
    "Płatki kukurydziane": 8.00,
    "Płatki owsiane": 5.00,
    "Kawa": 25.00,
    "Herbata": 9.00,
    "Sok pomarańczowy": 7.00,
}

tryb=st.radio("Wybierz tryb działania aplikacji", ["Quiz", "Konwerter jednostek", "Koszyk"])
for nazwa in produkty_sklep.keys():
    st.session_state[nazwa] = st.session_state.get(nazwa, 0)
def zmien_ilosc(nazwa, zmiana):
    st.session_state[nazwa] = max(0, st.session_state[nazwa] + zmiana)

#------------------------------1-----------------------------------
if tryb=="Quiz":
    st.title("Quiz o niemieckich samolotach z II wojny światowej")
    st.write("Zaznacz prawda lub fałsz dla każdego pytania.")
    with st.form("quiz"):
        odp=[]
        for pytanie, poprawna in pytania_do_quizu:
            odpowiedzial = st.radio(f"{pytanie}", ["Prawda", "Fałsz"], index=None, horizontal=True,)
            odp.append(odpowiedzial)
        potwierdzenie =st.form_submit_button("Potwierdź odpowiedzi")
    if potwierdzenie:
        punkty = 0
        for odpowiedz, (pytanie, poprawna) in zip(odp, pytania_do_quizu):
            if odpowiedz == poprawna:
                punkty += 1
        st.write(f"Twój wynik: {punkty} / {len(pytania_do_quizu)}")

#------------------------------2-----------------------------------
elif tryb=="Konwerter jednostek":
    st.title("Konwerter jednostek")
    rodzaj_konwersji = st.selectbox("Wybierz rodzaj konwersji", ["Kilogramy -> funty", "Kilometry -> mile", "Celsjusz -> Fahrenheit", "Fahrenheit -> Celsjusz", "Mile -> kilometry", "Funty -> kilogramy"])

    wartość = st.number_input("Wprowadź wartość do konwersji", value=0.0)
    if rodzaj_konwersji == "Kilogramy -> funty":
        wynik = wartość * 2.20462
        st.write(f"{wartość} kilogramów to {wynik:.2f} funtów.")
    elif rodzaj_konwersji == "Kilometry -> mile":
        wynik = wartość * 0.621371
        st.write(f"{wartość} kilometrów to {wynik:.2f} mil.")
    elif rodzaj_konwersji == "Celsjusz -> Fahrenheit":
        wynik = (wartość * 9/5) + 32
        st.write(f"{wartość} stopni Celsjusza to {wynik:.2f} stopni Fahrenheita.")
    elif rodzaj_konwersji == "Fahrenheit -> Celsjusz":
        wynik = (wartość - 32) * 5/9
        st.write(f"{wartość} stopni Fahrenheita to {wynik:.2f} stopni Celsjusza.")
    elif rodzaj_konwersji == "Mile -> kilometry":
        wynik = wartość * 1.60934
        st.write(f"{wartość} mil to {wynik:.2f} kilometrów.")
    elif rodzaj_konwersji == "Funty -> kilogramy":
        wynik = wartość * 0.453592
        st.write(f"{wartość} funtów to {wynik:.2f} kilogramów.")

#------------------------------3-----------------------------------
 
else:
    st.title("Lista zakupów")
    for nazwa, cena in produkty_sklep.items():
        k1, k2= st.columns([4, 2])
        k1.write(f"{nazwa} – {cena:.2f} zł")
        k2.number_input("Ilość", min_value=0, step=1, key=nazwa, label_visibility="collapsed")
    st.header("W koszyku")
    cena_razem = 0
    for nazwa, cena in produkty_sklep.items():
        ilosc = st.session_state[nazwa]
        if ilosc > 0:
            st.write(f"{nazwa} × {ilosc} = {ilosc * cena:.2f} zł")
            cena_razem += ilosc * cena
    if cena_razem == 0:
        st.write("Koszyk jest pusty.")
    st.write(f"Razem: {cena_razem:.2f} zł")