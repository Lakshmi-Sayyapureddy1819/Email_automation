# import csv
# import smtplib
# import ssl
# import getpass
# from email.mime.text import MIMEText
# from email.mime.multipart import MIMEMultipart
# from email.mime.image import MIMEImage

# def get_email_template_as_html():
#     """Returns the email body template as an HTML string."""
#     # Converted the template to HTML for formatting and image embedding
#     html_template = """
#     <p>I hope you’re doing well. I’m Nikhil Chaitanya from Protoprix (a unit of Namoona Enterprises Pvt Ltd), and I’m thrilled to share a special new product with you—our Formula 1 themed board game, proudly made in India.</p>
#     <p>Our game brings the thrill of Grand Prix racing right to your customers’ homes. It’s designed for families and friends (ages 8+) and offers:</p>
#     <ul>
#         <li><b>Smooth Gameplay</b>: Quick, engaging sessions of 30–45 minutes</li>
#         <li><b>High-Quality Components</b>: Beautiful track boards and pieces</li>
#         <li><b>Strategic Fun</b>: Encourages friendly competition</li>
#     </ul>
#     <p><b>Why You’ll Love It</b></p>
#     <ul>
#         <li><b>Fast Shipping</b>: 4–7 days from India to Indonesia</li>
#         <li><b>Trusted Quality</b>: Adheres to all international toy safety standards</li>
#     </ul>
#     <p>We believe this game will be a standout addition to your toy lineup and resonate with both children and adults who love Formula 1.</p>
#     <p>Could we set up a quick, no-pressure chat this week? I’d be happy to connect and share pricing details.</p>
#     <p>Thank you for your time, and I look forward to connecting!</p>
#     <p>Warm regards,<br>
#     A. Nikhil Chaitanya,<br>
#     Managing Director<br>
#     ProtoPrix (A unit of Namoona Enterprises Pvt Ltd)<br>
#     Registered Address:<br>
#     1st Floor, A-Hub, Andhra University Incubation Council,<br>
#     North Campus, Andhra University,<br>
#     Visakhapatnam, Andhra Pradesh, India - 530003<br>
#     Phone/WhatsApp: +91-6281460704<br>
#     Official Website: https://www.namoonagroup.com/
#     </p>
#     <br>
#     <p><img src="cid:logoimage"></p> 
#     """
#     # The <img src="cid:logoimage"> tag is a placeholder where the logo will be embedded.
#     return html_template

# def send_personalized_emails(csv_path, image_path):
#     """Reads a CSV and sends personalized HTML emails with an embedded image."""
    
#     # --- Email Configuration ---
#     sender_email = "lakshmi.charvy1819@gmail.com"
#     password = "ozps ofth docd buwj"   
#     smtp_server = "smtp.gmail.com"
#     port = 587
    
#     # --- Content ---
#     subject = "Bring F1 Excitement to Indonesian Families with Our Board Game"
#     html_body_template = get_email_template_as_html()
    
#     # --- Read the image file to embed ---
#     try:
#         with open(image_path, 'rb') as img_file:
#             logo_image_data = img_file.read()
#     except FileNotFoundError:
#         print(f"Error: The image file was not found at '{image_path}'. Please make sure it's in the same directory.")
#         return

#     # --- Connect and Send ---
#     context = ssl.create_default_context()
#     try:
#         server = smtplib.SMTP(smtp_server, port)
#         server.starttls(context=context)
#         server.login(sender_email, password)
#         print("Successfully logged into Gmail.")

#         with open(csv_path, mode='r', encoding='utf-8') as csv_file:
#             csv_reader = csv.DictReader(csv_file)
            
#             for row in csv_reader:
#                 recipient_email = row["Email ID"]
#                 name = row["Name"]
#                 company_name = row["Importer Company Name"]

#                 # Create the root message container as 'related' for embedding images
#                 message = MIMEMultipart('related')
#                 message["From"] = sender_email
#                 message["To"] = recipient_email
#                 message["Subject"] = subject
                
#                 # Create the personalized salutation and the HTML body
#                 salutation = f"<p>Dear {name}, {company_name},</p>"
#                 full_html_body = salutation + html_body_template
                
#                 # Attach the HTML part
#                 message.attach(MIMEText(full_html_body, "html"))
                
#                 # Create the image part and attach it
#                 logo_image = MIMEImage(logo_image_data)
#                 logo_image.add_header('Content-ID', '<logoimage>') # The ID must match the 'cid' in the HTML
#                 message.attach(logo_image)

#                 # Send the email
#                 server.sendmail(sender_email, recipient_email, message.as_string())
#                 print(f"Email successfully sent to {recipient_email}")

#     except smtplib.SMTPAuthenticationError:
#         print("Failed to send emails. Please check your App Password and try again.")
#     except Exception as e:
#         print(f"An error occurred: {e}")
#     finally:
#         if 'server' in locals() and server.is_connected():
#             server.quit()
#             print("SMTP server connection closed.")

# if __name__ == "__main__":
#     csv_file = 'hi.csv'
#     logo_file = 'logo.png' # 
#     send_personalized_emails(csv_file, logo_file)

import csv
import smtplib
import ssl
import getpass
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.image import MIMEImage

def get_email_template_as_html():
    """Returns the email body template as an HTML string."""
    html_template = """
    <p>I hope you’re doing well. I’m Nikhil Chaitanya from Protoprix (a unit of Namoona Enterprises Pvt Ltd), and I’m thrilled to share a special new product with you—our Formula 1 themed board game, proudly made in India.</p>
    <p>Our game brings the thrill of Grand Prix racing right to your customers’ homes. It’s designed for families and friends (ages 8+) and offers:</p>
    <ul>
        <li><b>Smooth Gameplay</b>: Quick, engaging sessions of 30–45 minutes</li>
        <li><b>High-Quality Components</b>: Beautiful track boards and pieces</li>
        <li><b>Strategic Fun</b>: Encourages friendly competition</li>
    </ul>
    <p><b>Why You’ll Love It</b></p>
    <ul>
        <li><b>Fast Shipping</b>: 4–7 days from India to Indonesia</li>
        <li><b>Trusted Quality</b>: Adheres to all international toy safety standards</li>
    </ul>
    <p>We believe this game will be a standout addition to your toy lineup and resonate with both children and adults who love Formula 1.</p>
    <p>Could we set up a quick, no-pressure chat this week? I’d be happy to connect and share pricing details.</p>
    <p>Thank you for your time, and I look forward to connecting!</p>
    <p>Warm regards,<br>
    A. Nikhil Chaitanya,<br>
    Managing Director<br>
    ProtoPrix (A unit of Namoona Enterprises Pvt Ltd)<br>
    Registered Address:<br>
    1st Floor, A-Hub, Andhra University Incubation Council,<br>
    North Campus, Andhra University,<br>
    Visakhapatnam, Andhra Pradesh, India - 530003<br>
    Phone/WhatsApp: +91-6281460704<br>
    Official Website: https://www.namoonagroup.com/
    </p>
    <br>
    <p><img src="cid:logoimage"></p> 
    """
    return html_template

def send_personalized_emails(csv_path, image_path):
    """Reads a CSV and sends personalized HTML emails with an embedded image."""
    
    # --- Email Configuration (using direct input for simplicity in this version) ---
    sender_email = "lakshmi.charvy1819@gmail.com"
    # --- WARNING: Less secure method. Delete your password after use. ---
    password = "ozps ofth docd buwj" # <-- REPLACE WITH YOUR 16-DIGIT APP PASSWORD

    smtp_server = "smtp.gmail.com"
    port = 587
    
    subject = "Bring F1 Excitement to Indonesian Families with Our Board Game"
    html_body_template = get_email_template_as_html()
    
    try:
        with open(image_path, 'rb') as img_file:
            logo_image_data = img_file.read()
    except FileNotFoundError:
        print(f"Error: The image file was not found at '{image_path}'. Please make sure it's in the same directory.")
        return

    server = None # Initialize server to None
    context = ssl.create_default_context()
    try:
        server = smtplib.SMTP(smtp_server, port)
        server.starttls(context=context)
        server.login(sender_email, password)
        print("Successfully logged into Gmail.")

        with open(csv_path, mode='r', encoding='utf-8') as csv_file:
            csv_reader = csv.DictReader(csv_file)
            
            for row in csv_reader:
                # --- FIX 1: Changed "Email ID" to "TO emails" to match your CSV file ---
                recipient_email = row["TO emails"]
                name = row["Name"]
                company_name = row["Importer Company Name"]

                message = MIMEMultipart('related')
                message["From"] = sender_email
                message["To"] = recipient_email
                message["Subject"] = subject
                
                salutation = f"<p>Dear {name}, {company_name},</p>"
                full_html_body = salutation + html_body_template
                
                message.attach(MIMEText(full_html_body, "html"))
                
                logo_image = MIMEImage(logo_image_data)
                logo_image.add_header('Content-ID', '<logoimage>')
                message.attach(logo_image)

                server.sendmail(sender_email, recipient_email, message.as_string())
                print(f"Email successfully sent to {recipient_email}")

    except KeyError as e:
        print(f"An error occurred: A column is missing or named incorrectly in your CSV file. Make sure you have 'Name', 'Importer Company Name', and 'TO emails' columns. Error: {e}")
    except smtplib.SMTPAuthenticationError:
        print("Failed to send emails. Please check your App Password and try again.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    finally:
        # --- FIX 2: Removed the incorrect ".is_connected()" check ---
        if server:
            server.quit()
            print("SMTP server connection closed.")

if __name__ == "__main__":
    # Ensure your CSV file is named correctly here
    csv_file = 'hi.csv' # <-- IMPORTANT: REPLACE WITH YOUR ACTUAL CSV FILENAME
    logo_file = 'logo.png'
    send_personalized_emails(csv_file, logo_file)