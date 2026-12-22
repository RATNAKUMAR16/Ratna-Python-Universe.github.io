# Java Student Record Utility

## Project Description
Represent a student label and a score, validate construction, and print a concise summary.

## Objective
Practice encapsulation, constructor validation, and object methods.

## Technologies Used
Java 17+ standard library.

## Requirements
JDK 17+.

## Working Principle
A `StudentRecord` stores a non-blank label and score between 0 and 100. The classification threshold is a demonstration rule, not an institutional grading policy.

## Implementation
The class uses private fields, accessors, and a formatted summary method.

## Execution Instructions
Compile with `javac -d /tmp/java-classes projects/java-student-utility/src/StudentRecord.java projects/java-student-utility/src/StudentUtility.java`, then run `java -cp /tmp/java-classes StudentUtility`.

## Circuit Diagram
Not applicable: this is a Java command-line utility.

## Results and Output
The program prints the explicitly constructed example record. It does not contain real student data.

## Applications
Object-oriented programming and simple student-record exercises.

## Future Improvements
Add CSV persistence, duplicate-ID validation, and unit tests.
