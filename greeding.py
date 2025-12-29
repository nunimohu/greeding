print("Hello World!")
print("My name is Chayanon Khampan from Pranarai School")
print("and i am founder of Nunimohu StudioLab Learn more at nunimohu.com")
def ask_visit_website():
    website = "nunimohu.com"
    while True:
        ans = input(f"Would you like to visit my website? Y/N\nWeb: {website}\n> ").strip().lower()
        if ans in ("y", "yes"):
            print(f"Nice. Opening: https://{website}")
            try:
                import webbrowser
                webbrowser.open(f"https://{website}")
            except Exception as e:
                print(f"Couldn't open the browser automatically: {e}")
                print(f"Manually open: https://{website}")
            break
        elif ans in ("n", "no"):
            print("Okay. Your loss.")
            break
        else:
            print("Type Y or N. Not a novel.")

if __name__ == "__main__":
    ask_visit_website()
