import './TopicComponent.css';
import React, { useState, useEffect, useRef } from 'react';

import hljs from 'highlight.js';
import 'highlight.js/styles/monokai.css';

function TopicComponent() {
    const topicDetails = {
        Datatypes: "On datatypes, students identified the correct datatype for four variables from the following common Python datatypes: int, float, str, bool, list. Example:",
        Operators: "Students were tested on the behavior of the + operator with different datatypes. Each task required them to determine the value of the variable result:",
        Variables: "These tasks focused on variable re-assignment. Students were asked to find the values of these three variables after line 7:",
        Booleans: "In these tasks, students evaluated a series of boolean expressions to determine if they were True or False. Examples included:",
        Conditionals: "For the tasks on conditionals, students examined four different if statements and determined which print statements would execute:",
        Loops: "On loops, students traced the execution of while and for loops, following how variables were reassigned within each loop. For example:",
        Lists: "On lists, the students determined the output of code snippets that involved list indexing and manipulation. For example:",
        Functions: "The final 9 tasks applied previous concepts within functions, assessing the students' understanding of function calls, parameters/arguments, and return statements. This example combines list indexing and function use:",
    };

    const topicCode = {
        Datatypes: `1   a = 123\n2   b = 1.23\n3   c = '123'\n4   d = [1, 2, 3]`,
        Variables: `1   a = 10\n2   b = 20\n3   c = 30\n4\n5   a = c\n6   b = a\n7   c = b`,
        Operators: `1   c = '123'\n2   result = c + c`,
        Booleans: `1   100 == 100\n2   (10*2) < 9\n3   (5 < 7) and (4 > 5)\n4   True or False\n5   not (n < 10)`,
        Conditionals: `1   if (10*2) < 9:\n2       print(1)\n3   else:\n4       print(2)`,
        Loops: `1   n = 0\n2   while n < 10:\n3       n = n + 1\n4   print(n)`,
        Lists: `1   ls = [10, 20, 30]\n2   ls[1] = ls[1] + 5\n3   print(ls[1])`,
        Functions: `1   def f(n, ls):\n2       return ls[n]\n3   print(f(2, ['a', 'b', 'c']))`,
    };

    const [currentTopic, setCurrentTopic] = useState('Datatypes');
    const [activeTopic, setActiveTopic] = useState('Datatypes'); // Track the active topic
    const codeRef = useRef(null);

    const handleTopicClick = (topic) => {
        setCurrentTopic(topic);
        setActiveTopic(topic); // Update the active topic
    };

    useEffect(() => {
        if (codeRef.current) {
            codeRef.current.removeAttribute('data-highlighted');
            // Highlight the code block
            hljs.highlightElement(codeRef.current);
        }
    }, [currentTopic]);

    return (
        <div className="information-section">
            <div className="topic-container">
                <div className="topic-section">
                    <h3>Which programming topics are tested?</h3>
                    <p>The students are tested in eight different programming topics typically taught in introductory programming courses. Click on them for more info.</p>
                    <ul className="topics-list">
                        {Object.keys(topicDetails).map((topic) => (
                            <li
                                key={topic}
                                onClick={() => handleTopicClick(topic)}
                                className={activeTopic === topic ? 'active' : ''} // Add 'active' class if this topic is active
                            >
                                {topic}
                            </li>
                        ))}
                    </ul>
                </div>
                <div className="popup-container">
                    <div className="popup-content">
                        <h2>{currentTopic}</h2>
                        <p>{topicDetails[currentTopic]}</p>
                        <pre>
                            <code ref={codeRef} className="language-python">
                                {topicCode[currentTopic]}
                            </code>
                        </pre>
                    </div>
                </div>
            </div>
        </div>
    );
}

export default TopicComponent;
