class Android:
    def show_features(self):
        print("Android: Customization and Play Store")


class iPhone:
    def show_features(self):
        print("iPhone: iOS and App Store")


class WindowsPhone:
    def show_features(self):
        print("Windows Phone: Windows operating system")


phones = [Android(), iPhone(), WindowsPhone()]

for phone in phones:
    phone.show_features()