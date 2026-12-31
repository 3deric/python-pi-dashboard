class TextLocalization():
    def __init__(self):
        self.localization = {
            'Delayed'   : 'Verspätet',
            'InTime'    : 'Pünktlich',
            'N/A'       : 'Unbekannt',
            'Transport' : 'Abfahrten',
            'Weather'   : 'Wetter',
            'Day Graph' : 'Verlauf',
            'Calendar'  : 'Kalender',
            'January'   : 'Januar',
            'February'  : 'Februar',
            'March'     : 'März',
            'April'     : 'April',
            'May'       : 'Mai',
            'June'      : 'Juni',
            'July'      : 'Juli',
            'August'    : 'August',
            'September' : 'September',
            'October'   : 'Oktober',
            'November'  : 'November',
            'December'  : 'Dezember',
            'Monday'    : 'Montag',
            'Tuesday'   : 'Dienstag',
            'Wednesday' : 'Mittwoch',
            'Thursday'  : 'Donnerstag',
            'Friday'    : 'Freitag',
            'Saturday'  : 'Samstag',
            'Sunday'    : 'Sonntag'
        }

    def get_loc(self, text : str) -> str:
        return self.localization[text] if  text in self.localization else text

if __name__ == '__main__':
    loc = TextLocalization()
    print(loc.get_loc('InTime'))