const express = require("express");
const app = express();

// Middleware to parse JSON
app.use(express.json());

// In-memory student storage
let students = [];

// Add a student
app.post("/add", (req, res) => {
    if (!req.body || Object.keys(req.body).length === 0) {
        return res.status(400).json({ message: "No data provided" });
    }

    students.push(req.body);
    res.status(201).json({ message: "Student added successfully" });
});

// View all students
app.get("/students", (req, res) => {
    res.status(200).json(students);
});

// Start server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server running on http://localhost:${PORT}`);
});
