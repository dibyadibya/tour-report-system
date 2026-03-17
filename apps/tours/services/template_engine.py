def generate_report_text(tour):
  
    date = tour.date.strftime("%d-%m-%Y")

    text = f"""
On {date}, the undersigned left {tour.start_location}
and proceeded to {tour.destination} for the purpose of
{tour.purpose}.

The journey covered approximately {tour.kms} kilometers.

After completion of the assigned work, the officer returned
to headquarters the same day.
"""

    return text