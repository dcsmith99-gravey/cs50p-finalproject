   # Restaurant Roulette Project
    #### Video Demo:  <URL HERE>
    #### Description:

    This program is a simple command line tool that allows users to add restaurants to a csv file and pick a restaurant at random from that csv file. It's essentially a way to help you decide where to eat if you're having trouble making a decision on your own.

    This program uses 3 built in python libraries: csv, os and random.

    The csv file contains the headers "name," "price," and "website." The name can be anything entered by the user while the price has to be one of three options, $, $$, or $$$. The website entered is cleaned and "https://www." is added if the website entered does not have it already.

    When the program is started, the code uses the os library and checks to see if the csv file with headers already exists. If the csv file does not exist, it is created with the name, price and website headers. Then the user if prompted if they want to add a new restaurant or pick a random restaurant. These are the two primary flows of the program. If the user wants to add a restaurant, they are prompted to enter the name, price and then the website. At any step, the user can enter "q" to quit the entire program.

    There is a function to ensure the user enters the price in the correct format. The program only accepts $, $$, or $$$ and white space is cleaned/stripped. If the user enters anything else, the program gives an error and tells the user the correct, accepted format.

    Finally, the user can enter a website. There is a function to check if the user enters "http" in which case it is replaced with "https." If there is no "http" or "https," then "https://" is added. The final check adds "www." if it does not exist already. Any white space is stripped/cleaned as well. This ensures every website has the format "https://www.website.com."

    The program will loop and continue asking the user for inputs until they enter "q" to quit the program. If the user quits at either the name, price or website step, no data is saved to the csv. The csv data is not saved until after the website is entered.

    If the user starts the program and chooses to pick a random restaurant, a function runs that reads the csv file and picks a random option from a list of rows containing the csv data. If the csv file is empty and there are no restaurants, the user is told to add some restaurants first.

    The test file contains tests that test 3 of the functions from the project. First, we test that a csv file exists and if not one is created with the appropriate headers. Then we test 3 different website inputs. We test that http is replaced, and that https:// and www are added appropriately. Finally we test price entered. We ensure spaces are stripped and that $, $$, and $$$ are accepted. We then test that strings and anything other than $, $$, and $$$ raise an error. We also check that "q" quits the program for both the price and website inputs.

