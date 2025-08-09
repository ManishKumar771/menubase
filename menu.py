import streamlit as st
import os
import io
import pandas as pd
import numpy as np

# ----------- PAGE CONFIGURATION -----------
st.set_page_config(
    page_title="🚀 My Project Showcase",
    page_icon="🚀",
    layout="wide"
)

# ----------- SIDEBAR NAVIGATION -----------
app_sections = [
    "🏠 Home Dashboard",
    "🗒️ Task Manager",
    "💡 AI Prompt Lab",
    "🐍 Python Snippets",
    "🤖 ML Playground",
    "📄 Project Summaries",
    "⚙️ App Preferences"
]

with st.sidebar:
    st.title("🧭 Navigation Panel")
    st.write("---")
    active_page = st.selectbox("Select a section to visit", app_sections)

# ----------- HOME PAGE -----------
if active_page.startswith("🏠"):
    st.title("🚀 Welcome to My Project Showcase")
    st.markdown("This interactive dashboard is a collection of my personal projects, tools, and ML experiments. Each tool has its own dedicated section.")
    st.info("Built with Python and Streamlit to demonstrate various programming and data science concepts. 📚")
    st.link_button("🌐 View My Web Portfolio", "https://manish-ef.netlify.app/")

# ----------- TO-DO LIST APP -----------
elif active_page.startswith("🗒️"):
    st.title("🗒️ Simple Task Manager")

    if "task_list" not in st.session_state:
        st.session_state.task_list = []

    def add_task_to_list():
        task_content = st.session_state.new_task_input.strip()
        if task_content:
            st.session_state.task_list.append({"text": task_content, "is_done": False})
            st.session_state.new_task_input = ""

    def remove_completed_tasks():
        st.session_state.task_list = [t for t in st.session_state.task_list if not t["is_done"]]

    st.text_input(
        "Enter a new task to remember:",
        key="new_task_input",
        on_change=add_task_to_list,
        placeholder="e.g., Finish the Streamlit app"
    )

    st.write("---")

    if not st.session_state.task_list:
        st.warning("Your to-do list is empty. Add a task above to get started!")
    else:
        for i, task in enumerate(st.session_state.task_list):
            st.session_state.task_list[i]["is_done"] = st.checkbox(
                task["text"], value=task["is_done"], key=f"task_item_{i}"
            )

        if any(t["is_done"] for t in st.session_state.task_list):
            st.button("🧹 Clear Completed Tasks", on_click=remove_completed_tasks)

# ----------- PROMPT LAB -----------
# ----------- PROMPT LAB -----------
elif active_page.startswith("💡"):
    st.title("💡 AI Prompt Laboratory")
    st.markdown("Experiment with generative AI by providing your own prompts.")

    google_api_key = st.text_input("Enter Your Google API Key:", type="password",
                                   help="Your key is required to communicate with the model.")
    prompt_text = st.text_area("Your Prompt:", height=200,
                               placeholder="e.g., Write a short story about a robot who discovers music.")

    model_choice = st.radio("Select Model:", ["gemini-1.5-flash (Fast, Higher Limits)", "gemini-1.5-pro (High Quality)"],
                            index=0)

    def generate_ai_response(api_key, user_prompt, model_name):
        import google.generativeai as genai
        genai.configure(api_key=api_key)
        try:
            model = genai.GenerativeModel(model_name)
            response = model.generate_content(user_prompt)
            return response.text
        except Exception as e:
            error_msg = str(e)
            if "429" in error_msg:
                return "⚠ Quota limit reached! Try again later or switch to gemini-1.5-flash."
            elif "500" in error_msg:
                return "⚠ Server error from API. Please retry."
            else:
                return f"⚠ Error: {error_msg}"

    if st.button("✨ Generate Response"):
        if not google_api_key.strip():
            st.error("❗ The Google API Key is missing. Please enter it above.")
        elif not prompt_text.strip():
            st.error("❗ The prompt cannot be empty. Please enter some text.")
        else:
            selected_model = "gemini-1.5-pro" if "pro" in model_choice else "gemini-1.5-flash"
            output_text = generate_ai_response(google_api_key, prompt_text, selected_model)
            st.success("✅ AI Response Generated Successfully:")
            st.markdown(output_text)


# ----------- PYTHON TOOLS -----------
elif active_page.startswith("🐍"):
    st.title("🐍 Python Snippets & Tools")
    
    tool_selection = [
        "System RAM Usage", "Send WhatsApp Message (Twilio)", "Send Standard Email (SMTP)",
        "Send SMS Text (Twilio)", "Make Automated Call (Twilio)", "Perform Google Search",
        "Scrape Images from Website", "Post a Tweet (X/Twitter API)"
    ]
    selected_tool = st.selectbox("Choose a utility script to run:", tool_selection)
    st.write("---")

    if selected_tool == "System RAM Usage":
        st.header("💻 System RAM Usage")
        try:
            import psutil
            mem = psutil.virtual_memory()
            st.write(f"💾 **Total RAM:** {mem.total / (1024 ** 3):.2f} GB")
            st.write(f"📦 **Available RAM:** {mem.available / (1024 ** 3):.2f} GB")
            st.write(f"🔥 **Used RAM:** {mem.used / (1024 ** 3):.2f} GB")
            st.progress(mem.percent / 100)
            st.write(f"📊 **Current Usage:** {mem.percent}%")
        except ImportError:
            st.error("The `psutil` library is not installed. Please run: `pip install psutil`")

    elif selected_tool == "Send WhatsApp Message (Twilio)":
        st.header("💬 Send WhatsApp Message via Twilio")
        from twilio.rest import Client
        sid = st.text_input("Twilio Account SID")
        token = st.text_input("Twilio Auth Token", type="password")
        to_number = st.text_input("Recipient's WhatsApp Number", value="+91")
        msg_body = st.text_area("Message Content", "Hello from my Streamlit app!")
        if st.button("Dispatch WhatsApp Message"):
            try:
                client = Client(sid, token)
                message = client.messages.create(from_='whatsapp:+14155238886', body=msg_body, to=f"whatsapp:{to_number}")
                st.success(f"Message sent! SID: {message.sid}")
            except Exception as e:
                st.error(f"Failed to send: {e}")

    elif selected_tool == "Send Standard Email (SMTP)":
        st.header("📧 Send Email via SMTP")
        import smtplib
        sender_email = st.text_input("Your Email Address (Sender)")
        app_password = st.text_input("Your App Password", type="password", help="Use an app-specific password for services like Gmail.")
        receiver_email = st.text_input("Recipient's Email Address")
        email_subject = st.text_input("Email Subject")
        email_body = st.text_area("Email Body")
        if st.button("Send Email"):
            try:
                with smtplib.SMTP('smtp.gmail.com', 587) as server:
                    server.starttls()
                    server.login(sender_email, app_password)
                    message = f"Subject: {email_subject}\n\n{email_body}"
                    server.sendmail(sender_email, receiver_email, message)
                st.success("Email sent successfully!")
            except Exception as e:
                st.error(f"Failed to send email: {e}")

    elif selected_tool == "Send SMS Text (Twilio)":
        st.header("📱 Send SMS via Twilio")
        from twilio.rest import Client
        sid = st.text_input("Twilio Account SID")
        token = st.text_input("Twilio Auth Token", type="password")
        recipient_num = st.text_input("Recipient Phone Number", value="+91")
        sms_text = st.text_area("SMS Message")
        if st.button("Send SMS"):
            try:
                client = Client(sid, token)
                msg = client.messages.create(body=sms_text, from_='+12314344553', to=recipient_num)
                st.success(f"SMS sent! SID: {msg.sid}")
            except Exception as e:
                st.error(f"Failed to send SMS: {e}")

    elif selected_tool == "Make Automated Call (Twilio)":
        st.header("📞 Make Automated Call via Twilio")
        from twilio.rest import Client
        sid = st.text_input("Twilio Account SID")
        token = st.text_input("Twilio Auth Token", type="password")
        recipient_num = st.text_input("Recipient Phone Number", value="+91")
        if st.button("Initiate Call"):
            try:
                client = Client(sid, token)
                call = client.calls.create(
                    twiml='<Response><Say>This is an automated call from a Python script.</Say></Response>',
                    to=recipient_num,
                    from_='+12314344553'
                )
                st.success(f"Call initiated! SID: {call.sid}")
            except Exception as e:
                st.error(f"Failed to start call: {e}")

    elif selected_tool == "Perform Google Search":
        st.header("🔍 Perform a Google Search")
        try:
            from googlesearch import search
            query = st.text_input("What would you like to search for?")
            if st.button("Search Google"):
                st.write(f"Top 10 results for '{query}':")
                results = list(search(query, num_results=10))
                for r in results:
                    st.write(f"- {r}")
        except ImportError:
            st.error("The `googlesearch-python` library is required. Please run: `pip install googlesearch-python`")

    elif selected_tool == "Scrape Images from Website":
        st.header("🖼️ Scrape Images from a Website")
        import requests
        from bs4 import BeautifulSoup
        from urllib.parse import urljoin
        
        target_site = st.text_input("Enter Website URL", placeholder="https://www.example.com")
        if st.button("Scrape Images"):
            try:
                response = requests.get(target_site)
                response.raise_for_status()
                soup = BeautifulSoup(response.text, "html.parser")
                img_urls = [urljoin(target_site, img.get("src")) for img in soup.find_all("img") if img.get("src")]
                
                if img_urls:
                    st.success(f"Found {len(img_urls)} images:")
                    for img in img_urls:
                        st.write(img)
                else:
                    st.warning("No images found on the page.")
            except Exception as e:
                st.error(f"An error occurred during scraping: {e}")

    elif selected_tool == "Post a Tweet (X/Twitter API)":
        st.header("🐦 Post a Tweet")
        try:
            import tweepy
            st.info("Requires Twitter API v2 credentials.")
            consumer_key = st.text_input("API Key")
            consumer_secret = st.text_input("API Key Secret", type="password")
            access_token = st.text_input("Access Token")
            access_token_secret = st.text_input("Access Token Secret", type="password")
            tweet_content = st.text_area("What's happening?!")
            
            if st.button("Post Tweet"):
                client = tweepy.Client(
                    consumer_key=consumer_key, consumer_secret=consumer_secret,
                    access_token=access_token, access_token_secret=access_token_secret
                )
                response = client.create_tweet(text=tweet_content)
                st.success(f"Tweet posted successfully! ID: {response.data['id']}")
        except ImportError:
            st.error("The `tweepy` library is not installed. Please run: `pip install tweepy`")

# ----------- MACHINE LEARNING CORNER -----------
elif active_page.startswith("🤖"):
    st.title("🤖 Machine Learning Playground")
    st.markdown("Explore various machine learning and NLP tasks with these interactive demos.")
    
    ml_demo_options = [
        "Travel Budget Predictor [Linear Regression]", "Salary Estimator [Joblib Model Loading]",
        "Fill Missing Data [Imputation]", "Part-of-Speech Tagging [spaCy]", "Lemmatization Demo [spaCy]",
        "Sentence Dependency Parsing [spaCy]", "Text Sentiment Analysis [TextBlob]",
        "Inspect GPT-2 Model [Transformers]", "Simple CNN Architecture [TensorFlow]"
    ]
    selected_ml_demo = st.selectbox("Choose an ML demo to explore:", ml_demo_options)
    st.write("---")

    if selected_ml_demo.startswith("Travel Budget Predictor"):
        st.header("✈️ Travel Budget Predictor")
        st.write("This demo uses a simple Linear Regression model trained on sample data to estimate travel costs.")
        from sklearn.linear_model import LinearRegression

        travel_data = {
            'city': ['Mumbai', 'Delhi', 'Bangalore', 'Goa', 'Pune'],
            'avg_cost_per_night': [1000, 1500, 2000, 2500, 3000], 'safety_score': [7, 8, 6, 9, 7],
            'wifi_quality': [6, 8, 7, 9, 8], 'transport_cost_per_day': [200, 300, 250, 350, 400],
            'monthly_rent_budget_room': [8000, 10000, 12000, 15000, 18000], 'meal_cost_average': [150, 200, 250, 300, 350],
            'co_working_spaces_available': [1, 1, 0, 1, 0], 'daily_budget_minimum': [1500, 2000, 1800, 2500, 2200]
        }
        df = pd.DataFrame(travel_data)
        features = ['avg_cost_per_night','safety_score','wifi_quality','transport_cost_per_day', 'monthly_rent_budget_room','meal_cost_average','co_working_spaces_available']
        target = 'daily_budget_minimum'
        X, y = df[features], df[target]
        model = LinearRegression().fit(X, y)

        st.subheader("Enter details for a new city to predict its budget:")
        c1, c2 = st.columns(2)
        city_name = c1.text_input("City Name", value="Your City")
        num_days = c2.number_input("Number of Days Staying", min_value=1, value=30)
        avg_cost = c1.number_input("Avg. Cost per Night (₹)", value=1800.0)
        safety = c1.slider("Safety Score (1-10)", 1, 10, 8)
        wifi = c1.slider("Wi-Fi Quality (1-10)", 1, 10, 8)
        transport = c2.number_input("Daily Transport Cost (₹)", value=300.0)
        rent = c2.number_input("Monthly Rent for a Room (₹)", value=11000.0)
        meal_cost = c2.number_input("Average Meal Cost (₹)", value=250.0)
        coworking = c1.selectbox("Coworking Spaces Available?", ["Yes", "No"])
        coworking_int = 1 if coworking == "Yes" else 0
        
        if st.button("Calculate Budget"):
            input_features = np.array([[avg_cost, safety, wifi, transport, rent, meal_cost, coworking_int]])
            predicted_daily_budget = model.predict(input_features)[0]
            total_estimated_budget = int(round(predicted_daily_budget * num_days))
            st.success(f"### Estimated Budget for {num_days} days in {city_name}: **₹{total_estimated_budget:,}**")

        with st.expander("View Training Data"):
            st.dataframe(df)

    elif selected_ml_demo.startswith("Salary Estimator"):
        st.header("💼 Salary Estimator")
        st.write("Load a pre-trained `.joblib` model or train a simple one here to predict salary based on experience.")
        try:
            import joblib
            from sklearn.linear_model import LinearRegression
        except ImportError:
            st.error("Required libraries not found. Run: `pip install joblib scikit-learn`")
            st.stop()

        salary_model = None
        uploaded_file = st.file_uploader("Upload your trained model (.joblib or .pkl)", type=["joblib", "pkl"])
        
        if uploaded_file is not None:
            try:
                salary_model = joblib.load(uploaded_file)
                st.success("Model loaded successfully from uploaded file.")
            except Exception as e:
                st.error(f"Failed to load the uploaded model: {e}")
        
        st.write("OR")
        
        if st.button("Train a Simple Demo Model"):
            X_train = np.array([[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]])
            y_train = np.array([30000, 35000, 42000, 50000, 60000, 70000, 85000, 100000, 120000, 150000])
            salary_model = LinearRegression().fit(X_train, y_train)
            st.success("A simple demo model has been trained and is ready for use.")

        if salary_model:
            st.write("---")
            experience_years = st.number_input("Years of Experience:", min_value=0, max_value=50, value=5)
            if st.button("Predict Salary"):
                predicted_salary = salary_model.predict([[experience_years]])
                st.success(f"### Estimated Salary: **₹{predicted_salary[0]:,.2f}**")
        else:
            st.info("Please upload a model or train a demo model to make a prediction.")

    elif selected_ml_demo.startswith("Fill Missing Data"):
        st.header("🔧 Missing Data Imputation")
        st.write("This demo fills missing 'Fare' values with the median and 'Age' values using a regression model. Uses a Titanic-like dataset.")
        
        uploaded_csv = st.file_uploader("Upload a CSV file (e.g., Titanic 'test.csv')", type=["csv"])
        if uploaded_csv:
            from sklearn.linear_model import LinearRegression
            df = pd.read_csv(uploaded_csv)
            st.subheader("Original Data Overview")
            st.write("Missing values before imputation:")
            st.write(df.isnull().sum())
            
            df_imputed = df.copy()

            if 'Fare' in df_imputed.columns and df_imputed['Fare'].isnull().any():
                df_imputed['Fare'].fillna(df_imputed['Fare'].median(), inplace=True)

            required_cols = ['Age', 'Pclass', 'SibSp', 'Parch', 'Fare']
            if all(col in df_imputed.columns for col in required_cols):
                observed = df_imputed.dropna(subset=['Age'])
                missing = df_imputed[df_imputed['Age'].isnull()]
                
                if not missing.empty and not observed.empty:
                    X_obs = observed[['Pclass','SibSp','Parch','Fare']]
                    y_obs = observed['Age']
                    reg = LinearRegression().fit(X_obs, y_obs)
                    
                    X_miss = missing[['Pclass','SibSp','Parch','Fare']]
                    predicted_ages = reg.predict(X_miss)
                    df_imputed.loc[df_imputed['Age'].isnull(), 'Age'] = predicted_ages
                    
                    st.subheader("Imputed Data Overview")
                    st.write("Missing values after imputation:")
                    st.write(df_imputed.isnull().sum())
                    st.write("Sample of imputed data:")
                    st.dataframe(df_imputed.head())
            else:
                st.error("The uploaded CSV is missing one or more required columns: 'Age', 'Pclass', 'SibSp', 'Parch', 'Fare'.")
    
    elif selected_ml_demo.startswith("Part-of-Speech Tagging"):
        st.header("🏷️ Part-of-Speech (POS) Tagging")
        text_to_tag = st.text_input("Enter a sentence:", value="Apple is looking at buying U.K. startup for $1 billion.")
        if st.button("Run POS Tagger"):
            try:
                import spacy
                nlp = spacy.load("en_core_web_sm")
                doc = nlp(text_to_tag)
                pos_data = [(token.text, token.pos_, token.tag_, spacy.explain(token.tag_)) for token in doc]
                st.table(pd.DataFrame(pos_data, columns=["Token", "Coarse POS", "Fine-Grained Tag", "Description"]))
            except (ImportError, OSError):
                st.error("spaCy or its model is not installed. Run:\n`pip install spacy`\n`python -m spacy download en_core_web_sm`")

    elif selected_ml_demo.startswith("Lemmatization Demo"):
        st.header("📖 Lemmatization and POS")
        st.write("This shows how spaCy correctly identifies the base form (lemma) and part of speech for the ambiguous word 'read'.")
        if st.button("Run Lemmatization Example"):
            try:
                import spacy
                nlp = spacy.load("en_core_web_sm")
                sentences = ["I read books on AI every day.", "Yesterday, I read a book on AI."]
                lemma_results = []
                for sent in sentences:
                    doc = nlp(sent)
                    for token in doc:
                        if token.text.lower() == "read":
                            lemma_results.append((sent, token.text, token.lemma_, token.pos_))
                st.table(pd.DataFrame(lemma_results, columns=["Original Sentence", "Token", "Lemma", "Part of Speech"]))
            except (ImportError, OSError):
                st.error("spaCy is not properly installed. See installation instructions in the POS Tagger demo.")
                
    elif selected_ml_demo.startswith("Sentence Dependency Parsing"):
        st.header("🔗 Sentence Dependency Parsing")
        text_to_parse = st.text_input("Enter a sentence:", value="The quick brown fox jumps over the lazy dog.")
        if st.button("Parse Dependencies"):
            try:
                import spacy
                from spacy import displacy
                nlp = spacy.load("en_core_web_sm")
                doc = nlp(text_to_parse)
                html = displacy.render(doc, style="dep", jupyter=False)
                st.write(html, unsafe_allow_html=True)
            except (ImportError, OSError):
                st.error("spaCy is not properly installed. See installation instructions in the POS Tagger demo.")

    elif selected_ml_demo.startswith("Text Sentiment Analysis"):
        st.header("😃 Text Sentiment Analysis")
        text_to_analyze = st.text_area("Enter text to analyze its sentiment:", "Streamlit is an amazingly simple and powerful tool for data scientists!")
        if st.button("Analyze Sentiment"):
            try:
                from textblob import TextBlob
                blob = TextBlob(text_to_analyze)
                sentiment = blob.sentiment
                st.write(f"**Polarity:** `{sentiment.polarity:.3f}` (Ranges from -1 [Negative] to +1 [Positive])")
                st.write(f"**Subjectivity:** `{sentiment.subjectivity:.3f}` (Ranges from 0 [Objective] to 1 [Subjective])")
            except ImportError:
                st.error("The `textblob` library is required. Please run: `pip install textblob`")

    elif selected_ml_demo.startswith("Inspect GPT-2 Model"):
        st.header("🤖 Inspecting GPT-2 with Transformers")
        st.write("View the configuration of the 'gpt2' model or perform a forward pass (requires PyTorch).")
        try:
            from transformers import GPT2Config
            if st.button("Show GPT-2 Configuration"):
                config = GPT2Config.from_pretrained("gpt2")
                st.json({
                    "Layers": config.n_layer, "Heads": config.n_head,
                    "Embedding Size": config.n_embd, "Activation": config.activation_function
                })
            
            if st.checkbox("Load model for a forward pass (downloads ~500MB)"):
                if st.button("Load Model & Run Sample"):
                    try:
                        import torch
                        from transformers import GPT2Model, GPT2Tokenizer
                        model = GPT2Model.from_pretrained("gpt2")
                        tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
                        inputs = tokenizer("Hello, world!", return_tensors="pt")
                        outputs = model(**inputs)
                        st.success("Model loaded and forward pass completed.")
                        st.write("Shape of the last hidden state:", outputs.last_hidden_state.shape)
                    except ImportError:
                        st.error("`torch` is required for this step. Run: `pip install torch`")
                    except Exception as e:
                        st.error(f"Error loading model: {e}")
        except ImportError:
            st.error("The `transformers` library is required. Run: `pip install transformers`")

    elif selected_ml_demo.startswith("Simple CNN Architecture"):
        st.header("🧱 Simple CNN Block with TensorFlow")
        st.write("This creates a basic Keras model with a Convolutional and Pooling layer and displays its summary.")
        if st.button("Create Model and Show Summary"):
            try:
                import tensorflow as tf
                from tensorflow.keras.layers import Input, Conv2D, MaxPooling2D
                from tensorflow.keras.models import Model
                
                img_input = Input(shape=(64, 64, 3))
                x = Conv2D(filters=32, kernel_size=3, activation='relu', padding='same')(img_input)
                output = MaxPooling2D(pool_size=2)(x)
                cnn_block_model = Model(inputs=img_input, outputs=output)
                
                summary_buffer = io.StringIO()
                cnn_block_model.summary(print_fn=lambda s: summary_buffer.write(s + "\n"))
                st.text(summary_buffer.getvalue())

            except ImportError:
                st.error("`tensorflow` is not installed. Please run: `pip install tensorflow`")

# ----------- REPORTS & NOTES PAGE -----------
elif active_page.startswith("📄"):
    st.title("📄 Project Summaries & Notes")
    st.markdown("Detailed descriptions of the purpose, technologies, and outcomes for each ML demo.")

    project_reports_data = {
        "Travel Budget Predictor": {
            "summary": "Estimates travel budgets using a simple linear regression model trained on a small, sample dataset of city features.",
            "tech": ["pandas", "numpy", "scikit-learn"],
            "steps": [
                "A toy dataset of 5 cities with various cost-related features is created.",
                "A `LinearRegression` model is trained with these features to predict the `daily_budget_minimum`.",
                "The app collects user inputs for a new city and uses the trained model to predict the daily and total budget for a specified duration."
            ],
            "outcome": "Provides a quick, illustrative budget estimate. Primarily serves as an educational demo for a basic regression workflow.",
            "notes": "The model is trained on a very small, artificial dataset. For real-world use, a much larger and more diverse dataset would be necessary."
        },
        "Salary Estimator": {
            "summary": "Loads a pre-trained regression model from a `.joblib` file or trains a simple fallback model to predict salary based on years of experience.",
            "tech": ["joblib", "scikit-learn"],
            "steps": [
                "Allows the user to upload their own saved model file (`.joblib` or `.pkl`).",
                "If no model is uploaded, the user can train a simple demo model on the fly.",
                "Once a model is available, it takes 'years of experience' as input and predicts the corresponding salary."
            ],
            "outcome": "Demonstrates model persistence and loading, a key step in deploying machine learning models.",
            "notes": "The uploaded model must be a regression model that expects a single input feature (years of experience)."
        },
        "Fill Missing Data": {
            "summary": "Demonstrates two common strategies for data imputation on a Titanic-like dataset: median filling for 'Fare' and regression-based filling for 'Age'.",
            "tech": ["pandas", "scikit-learn"],
            "steps": [
                "The user uploads a CSV file.",
                "Missing values in the 'Fare' column are replaced with the column's median value.",
                "A linear regression model is trained on rows where 'Age' is known, using other features like 'Pclass' and 'Fare' to predict the missing 'Age' values."
            ],
            "outcome": "Produces a cleaned DataFrame where key missing values have been programmatically filled, making the data suitable for further analysis.",
            "notes": "Regression imputation assumes a linear relationship between features. This might not always be the best approach and should be validated."
        },
    }

    for title, info in project_reports_data.items():
        with st.expander(f"**{title}**"):
            st.markdown(f"**Summary:** {info['summary']}")
            st.write(f"**Technologies Used:** `{'`, `'.join(info['tech'])}`")
            st.markdown("**Process:**")
            for i, step in enumerate(info["steps"], 1):
                st.write(f"&nbsp;&nbsp;&nbsp;&nbsp;{i}. {step}")
            st.markdown(f"**Outcome:** {info['outcome']}")
            if "notes" in info:
                st.info(f"**Note:** {info['notes']}")


# ----------- PREFERENCES/SETTINGS PAGE -----------
elif active_page.startswith("⚙️"):
    st.title("⚙️ App Preferences")
    st.markdown("Configuration options and user settings for the application can be added here.")
    st.info("Potential features for this page could include theme selection (light/dark), setting default API keys, or managing cached data.")
    
    if st.button("Clear App Cache"):
        st.cache_data.clear()
        st.cache_resource.clear()
        st.success("Application cache has been cleared!")
