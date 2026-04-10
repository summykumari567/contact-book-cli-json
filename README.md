# 📇 Personal Contact Book CLI

A simple command-line contact book application built in Python with full CRUD operations and JSON file persistence.

---

## 🚀 Features

* ➕ Add new contacts (name, phone, email, category)
* 📄 View all contacts or filter by name/category
* ✏️ Edit existing contacts
* ❌ Delete contacts
* 📤 Export contacts to a text report
* ✅ Input validation for phone numbers and emails
* 💾 Data stored in a JSON file (persistent storage)

---

## 🛠️ Tech Stack

* Python
* JSON (for storage)
* CLI (Command Line Interface)

---

## 📂 Project Structure

```
contact-book-cli-json/
│
├── app.py
├── contacts.json
├── report.txt (generated)
└── README.md
```

---

## ▶️ How to Run

```bash
python app.py
```

---

## 💡 Commands

| Command       | Description       |
| ------------- | ----------------- |
| ADD           | Add a new contact |
| VIEW          | View all contacts |
| VIEW Work     | View by category  |
| EDIT <name>   | Edit a contact    |
| DELETE <name> | Delete a contact  |
| EXPORT        | Export contacts   |
| EXIT          | Exit program      |

---

## 🧪 Example Usage

```
ADD Alice 9876543210 alice@email.com Work
VIEW Work
```

Output:

```
📁 Work Contacts (1)
👤 Alice 📞 9876543210 ✉ alice@email.com
```

---

## ⚠️ Validation Rules

* Phone must be 10 digits
* Email must be valid format

---

## 🌱 Future Improvements

* Search optimization
* GUI (Tkinter / Web UI)
* Database integration (MongoDB / MySQL)
* REST API version

---

## 👩‍💻 Author

Summy

---

## ⭐ If you like this project

Give it a star ⭐ on GitHub!
