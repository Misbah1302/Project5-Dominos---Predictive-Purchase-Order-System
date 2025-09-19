# Dominos Order Prediction

This project is a Streamlit application named "Dominos Order Prediction" that allows users to filter pizzas and display the purchase order for the next week based on historical sales data.

## Project Structure

The project consists of the following files:

- `app.py`: The main entry point of the Streamlit application. This file contains the logic to load the purchase order data from the CSV file, create a user interface for filtering pizzas, and display the corresponding purchase order for the selected pizza.

- `purchase_order_next_week.csv`: This file contains the purchase order data for the next week, including details about the pizzas and the quantities of ingredients needed.

- `requirements.txt`: This file lists the dependencies required to run the Streamlit app, including Streamlit itself and any other necessary libraries.

- `README.md`: This documentation file provides an overview of the project and instructions on how to set up and run the Streamlit app.

## Installation

To run the Streamlit app, follow these steps:

1. Clone the repository or download the project files.
2. Navigate to the project directory.
3. Install the required dependencies using pip:

   ```
   pip install -r requirements.txt
   ```

## Running the Application

To start the Streamlit application, run the following command in your terminal:

```
streamlit run app.py
```

This will launch the application in your default web browser.

## Usage

Once the application is running, you can:

- Filter pizzas based on available options.
- View the purchase order for the next week, which includes the quantities of ingredients needed for the selected pizzas.

## Contributing

If you would like to contribute to this project, please feel free to submit a pull request or open an issue for discussion.

## License

This project is open-source and available under the MIT License.