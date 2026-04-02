"""
****************************************************************************
Additional info
 1. I declare that my work contains no examples of misconduct, such as
    plagiarism, or collusion.
 2. Any code taken from other sources is referenced within my code solution.
 3. Student ID: 20240555
 4. Date: 2025.11.01
****************************************************************************
"""
from graphics import *
import csv
import math

# Global data list to store CSV data
data_list = []

# Valid airport codes from specification 
VALID_AIRPORTS = {
    'LHR': 'London Heathrow',
    'MAD': 'Madrid Adolfo Suárez-Barajas',
    'CDG': 'Charles De Gaulle International',
    'IST': 'Istanbul Airport International',
    'AMS': 'Amsterdam Schiphol',
    'LIS': 'Lisbon Portela',
    'FRA': 'Frankfurt Main',
    'FCO': 'Rome Fiumicino',
    'MUC': 'Munich International',
    'BCN': 'Barcelona International'
}

# Valid airline codes from specification 
VALID_AIRLINES = {
    'BA': 'British Airways',
    'AF': 'Air France',
    'AY': 'Finnair',
    'KL': 'KLM',
    'SK': 'Scandinavian Airlines',
    'TP': 'TAP Air Portugal',
    'TK': 'Turkish Airlines',
    'W6': 'Wizz Air',
    'U2': 'easyJet',
    'FR': 'Ryanair',
    'A3': 'Aegean Airlines',
    'SN': 'Brussels Airlines',
    'EK': 'Emirates',
    'QR': 'Qatar Airways',
    'IB': 'Iberia',
    'LH': 'Lufthansa'
}


def load_csv(CSV_chosen):
    """
    This function loads any csv file by name into the list "data_list"
    YOU DO NOT NEED TO CHANGE THIS BLOCK OF CODE
    """
    global data_list
    data_list = []  # Clear previous data
    with open(CSV_chosen, 'r') as file:
        csvreader = csv.reader(file)
        header = next(csvreader)
        for row in csvreader:
            data_list.append(row)


def validate_airport_code():
    #Validates user input for airport code.
    while True:
        code = input("\nPlease enter the three-letter code for the departure city required: ").strip().upper()
        
        # Check length
        if len(code) != 3:
            print("Wrong code length - please enter a three-letter city code")
            continue
        
        # Check if valid airport
        if code not in VALID_AIRPORTS:
            print("Unavailable city code - please enter a valid city code")
            continue
        
        return code


def validate_year():
    #Validates user input for year.
    while True:
        year = input("Please enter the year required in the format YYYY: ").strip()
        
        # Check if it's a 4-digit number
        if not year.isdigit() or len(year) != 4:
            print("Wrong data type - please enter a four-digit year value")
            continue
        
        # Check range
        year_int = int(year)
        if year_int < 2000 or year_int > 2025:
            print("Out of range - please enter a value from 2000 to 2025")
            continue
        
        return year


def validate_airline_code():
    #Validates user input for airline code for histogram.
    while True:
        code = input("\nEnter a two-character Airline code to plot a histogram: ").strip().upper()
        
        if code not in VALID_AIRLINES:
            print("Unavailable Airline code please try again")
            continue
        
        return code


def calculate_outcomes():
    #Processes data_list and calculates all required outcomes.
    if not data_list:
        return None
    
    # 1. Total number of departure flights
    total_flights = len(data_list)
    
    # 2. Flights departing from Terminal 2
    terminal_2_flights = 0
    for row in data_list:
        if row[8] == '2':
            terminal_2_flights += 1
    
    # 3. Departures under 600 miles
    under_600_miles = 0
    for row in data_list:
        if int(row[5]) < 600:
            under_600_miles += 1
    
    # 4. Air France departures (AF prefix)
    af_flights = 0
    for row in data_list:
        if row[1][:2] == 'AF':
            af_flights += 1
    
    # 5. Flights departing in temperatures below 15°C
    below_15_flights = 0
    for row in data_list:
        weather = row[10]
        # Extract temperature (format: "18°C clear" or "18Â°C clear")
        temp_str = weather.split('°')[0].split('Â')[0]
        try:
            temp = int(temp_str)
            if temp < 15:
                below_15_flights += 1
        except ValueError:
            continue
    
    # 6. Average BA departures per hour
    ba_flights = 0
    for row in data_list:
        if row[1][:2] == 'BA':
            ba_flights += 1
    avg_ba_per_hour = round(ba_flights / 12, 2)
    
    # 7. Percentage of total departures that are BA
    if total_flights > 0:
        ba_percentage = round((ba_flights / total_flights) * 100, 2)
    else:
        ba_percentage = 0
    
    # 8. Percentage of AF flights with delayed departure
    af_delayed = 0
    for row in data_list:
        if row[1][:2] == 'AF' and row[2] != row[3]:
            af_delayed += 1
    
    if af_flights > 0:
        af_delayed_percentage = round((af_delayed / af_flights) * 100, 2)
    else:
        af_delayed_percentage = 0
    
    # 9. Total hours of rain
    rain_hours = set()
    for row in data_list:
        if 'rain' in row[10].lower():
            # Extract hour from scheduled departure time
            time_parts = row[2].split(':')
            hour = int(time_parts[0])
            rain_hours.add(hour)
    total_rain_hours = len(rain_hours)
    
    # 10. Least common destination(s)
    dest_counts = {}
    for row in data_list:
        dest_code = row[4]
        dest_counts[dest_code] = dest_counts.get(dest_code, 0) + 1
    
    if dest_counts:
        min_count = min(dest_counts.values())
        least_common_codes = []
        for code in dest_counts:
            if dest_counts[code] == min_count:
                least_common_codes.append(code)
        
        least_common_names = []
        for code in least_common_codes:
            least_common_names.append(VALID_AIRPORTS.get(code, code))
    else:
        least_common_names = []
    
    return {
        'total_flights': total_flights,
        'terminal_2_flights': terminal_2_flights,
        'under_600_miles': under_600_miles,
        'af_flights': af_flights,
        'below_15_flights': below_15_flights,
        'avg_ba_per_hour': avg_ba_per_hour,
        'ba_percentage': ba_percentage,
        'af_delayed_percentage': af_delayed_percentage,
        'total_rain_hours': total_rain_hours,
        'least_common_dest': least_common_names
    }


def display_outcomes(airport_code, year, outcomes):
    #Displays outcomes 
    airport_name = VALID_AIRPORTS[airport_code]

    print()
    print("*" * 80)
    print(f"File {airport_code}{year}.csv selected - Planes departing {airport_name} {year}")
    print()
    print("*" * 80)
    print(f"The total number of flights from this airport was {outcomes['total_flights']}")
    print(f"The total number of flights departing Terminal Two was {outcomes['terminal_2_flights']}")
    print(f"The total number of departures on flights under 600 miles was {outcomes['under_600_miles']}")
    print(f"There were {outcomes['af_flights']} Air France flights from this airport")
    print(f"There were {outcomes['below_15_flights']} flights departing in temperatures below 15 degrees")
    print(f"There was an average of {outcomes['avg_ba_per_hour']} British Airways flights per hour from this airport")
    print(f"British Airways planes made up {outcomes['ba_percentage']}% of all departures")
    print(f"{outcomes['af_delayed_percentage']}% of Air France departures were delayed")
    print(f"There were {outcomes['total_rain_hours']} hours in which rain fell")
    
    # Format least common destinations
    if len(outcomes['least_common_dest']) == 1:
        print(f"The least common destination is {outcomes['least_common_dest']}")
    else:
        print(f"The least common destinations are {outcomes['least_common_dest']}")


def save_to_file(airport_code, year, outcomes):
    #Saves outcomes to results.txt file (appending, not overwriting).
    airport_name = VALID_AIRPORTS[airport_code]
    
    with open('results.txt', 'a') as file:
        file.write("*" * 80 + "\n")
        file.write(f"File {airport_code}{year}.csv selected - Planes departing {airport_name} {year}\n")
        file.write("*" * 80 + "\n")
        file.write(f"The total number of flights from this airport was {outcomes['total_flights']}\n")
        file.write(f"The total number of flights departing Terminal Two was {outcomes['terminal_2_flights']}\n")
        file.write(f"The total number of departures on flights under 600 miles was {outcomes['under_600_miles']}\n")
        file.write(f"There were {outcomes['af_flights']} Air France flights from this airport\n")
        file.write(f"There were {outcomes['below_15_flights']} flights departing in temperatures below 15 degrees\n")
        file.write(f"There was an average of {outcomes['avg_ba_per_hour']} British Airways flights per hour from this airport\n")
        file.write(f"British Airways planes made up {outcomes['ba_percentage']}% of all departures\n")
        file.write(f"{outcomes['af_delayed_percentage']}% of Air France departures were delayed\n")
        file.write(f"There were {outcomes['total_rain_hours']} hours in which rain fell\n")
        
        if len(outcomes['least_common_dest']) == 1:
            file.write(f"The least common destination is {outcomes['least_common_dest']}\n")
        else:
            file.write(f"The least common destinations are {outcomes['least_common_dest']}\n")
        file.write("\n")


def create_histogram(airline_code, airport_code, year):
    #Uses graphics.py module to plot the histogram.
    # Get airline and airport names
    airline_name = VALID_AIRLINES[airline_code]
    airport_name = VALID_AIRPORTS[airport_code]
    
    # Count flights per hour for the selected airline
    hourly_counts = [0] * 12
    
    for row in data_list:
        if row[1][:2] == airline_code:
            # Extract hour from scheduled departure
            time_parts = row[2].split(':')
            hour = int(time_parts[0])
            if 0 <= hour < 12:
                hourly_counts[hour] += 1
    
    # Find maximum count for scaling
    max_count = max(hourly_counts)
    if max_count == 0:
        max_count = 1
    
    # Create window
    win = GraphWin("Histogram", 700, 500)
    win.setBackground("white")
    
    # Title
    title = Text(Point(350, 30), f"Departures by hour for {airline_name} from {airport_name} {year}")
    title.setSize(12)
    title.setStyle("bold")
    title.draw(win)
    
    # Y-axis label
    y_label = Text(Point(40, 250), "Hours")
    y_label.setSize(10)
    y_label.draw(win)
    
    # Additional y-axis labels
    time_label1 = Text(Point(40, 280), "00:00")
    time_label1.setSize(8)
    time_label1.draw(win)
    
    time_label2 = Text(Point(40, 300), "to")
    time_label2.setSize(8)
    time_label2.draw(win)
    
    time_label3 = Text(Point(40, 320), "12:00")
    time_label3.setSize(8)
    time_label3.draw(win)
    
    # Bar dimensions for horizontal bars
    bar_height = 25
    max_bar_width = 400
    start_x = 100
    start_y = 70
    
    # Define the pink/salmon color (matching specification)
    bar_color = color_rgb(240, 128, 128)  # Light coral/salmon pink
    
    # Draw horizontal bars and labels
    for hour in range(12):
        count = hourly_counts[hour]
        
        # Calculate bar width (scaled)
        if max_count > 0:
            bar_width = (count / max_count) * max_bar_width
        else:
            bar_width = 0
        
        # Y position for this bar
        y1 = start_y + (hour * (bar_height + 8))
        y2 = y1 + bar_height
        
        # X positions
        x1 = start_x
        x2 = start_x + bar_width
        
        # Draw bar (horizontal)
        bar = Rectangle(Point(x1, y1), Point(x2, y2))
        bar.setFill(bar_color)
        bar.setOutline(bar_color)
        bar.draw(win)
        
        # Draw hour label on left (Y-axis)
        hour_label = Text(Point(80, (y1 + y2) / 2), f"{hour:02d}")
        hour_label.setSize(9)
        hour_label.draw(win)
        
        # Draw count at end of bar
        if count > 0:
            count_text = Text(Point(x2 + 15, (y1 + y2) / 2), str(count))
            count_text.setSize(9)
            count_text.draw(win)
    
    # Wait for click to close - with error handling
    try:
        win.getMouse()
    except GraphicsError:
        pass  # Window was closed manually by user
    finally:
        try:
            win.close()
        except:
            pass  # Window already closed


def main():
    #Main program 
    while True:
        # Task A: Input Validation
        airport_code = validate_airport_code()
        year = validate_year()
        
        # Construct filename and load CSV
        selected_data_file = f"{airport_code}{year}.csv"
        
        try:
            load_csv(selected_data_file)
        except FileNotFoundError:
            print(f"Error: File {selected_data_file} not found.")
            continue
        except Exception as e:
            print(f"Error loading file: {e}")
            continue
        
        # Task B: Calculate and display outcomes
        outcomes = calculate_outcomes()
        
        if outcomes:
            display_outcomes(airport_code, year, outcomes)
            
            # Task C: Save to text file
            save_to_file(airport_code, year, outcomes)
            
            # Task D: Create histogram
            airline_code = validate_airline_code()
            create_histogram(airline_code, airport_code, year)
        
        # Task E: Loop or exit
        while True:
            response = input("Do you want to select a new data file? Y/N: ").strip().upper()
            
            if response == 'Y':
                # Clear data and continue main loop
                data_list.clear()
                break
            elif response == 'N':
                print("Thank you. End of run")
                return
            else:
                # Invalid input, ask again
                continue


# Run the program
if __name__ == "__main__":
    main()
