# import calendar
# print(calendar.weekheader(2))
#
# print(list(calendar.day_name))
# # qwe =  calendar.prmonth(2025,5)
# cal = calendar.Calendar()
#
# dates = cal.monthdatescalendar(2025, 5)
# print(dates)
import calendar
from datetime import datetime


def simple_calendar_html():
    """Простой календарь на текущий год"""
    year = datetime.now().year
    html = "<div style='display: flex; flex-wrap: wrap; gap: 20px;'>"

    for month in range(1, 13):
        html += f"<div style='margin: 10px;'>"
        html += f"<h3>{calendar.month_name[month]} {year}</h3>"
        html += "<table border='1' style='border-collapse: collapse;'>"

        # Заголовки дней недели
        html += "<tr>"
        for day in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]:
            html += f"<th style='padding: 5px;'>{day}</th>"
        html += "</tr>"

        # Дни месяца
        cal = calendar.monthcalendar(year, month)
        for week in cal:
            html += "<tr>"
            for day in week:
                if day == 0:
                    html += "<td style='padding: 5px; color: #ccc;'></td>"
                else:
                    html += f"<td style='padding: 5px;'>{day}</td>"
            html += "</tr>"

        html += "</table></div>"

    html += "</div>"
    return html


# Быстрое сохранение
# with open('simple_calendar.html', 'w', encoding='utf-8') as f:
#     f.write(f"<html><body>{simple_calendar_html()}</body></html>")

year = datetime.now().year
print(type(year))



for month in range(1, 13):
    print(month)
    print(calendar.month_name[month],year)
    cal = calendar.monthcalendar(year, month)
    print(cal)