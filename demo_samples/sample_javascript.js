// Sample JavaScript code with various quality issues for demonstration

// Poor function structure and naming
function calc(items) {
    var total = 0;
    for (var i = 0; i < items.length; i++) {
        total += items[i];
    }
    return total;
}

// Class with poor encapsulation
function UserManager() {
    this.users = {};
}

UserManager.prototype.addUser = function(name, email) {
    // No validation
    this.users[name] = email;
};

UserManager.prototype.getUser = function(name) {
    // No error handling
    return this.users[name];
};

UserManager.prototype.deleteUser = function(name) {
    // No existence check
    delete this.users[name];
};

// Poor async handling
function fetchUserData(userId) {
    fetch('/api/users/' + userId)
        .then(response => {
            return response.json();
        })
        .then(data => {
            console.log(data);
        })
        .catch(error => {
            console.log('Error');
        });
}

// Global variables and poor structure
var config = {
    apiUrl: 'https://api.example.com',
    timeout: 5000
};

function processData(data) {
    var result = [];
    for (var i = 0; i < data.length; i++) {
        if (data[i] > 0) {
            result.push(data[i] * 2);
        }
    }
    return result;
}

// Main execution
var numbers = [1, 2, 3, 4, 5];
var total = calc(numbers);
console.log('Total:', total);

var manager = new UserManager();
manager.addUser('John', 'john@example.com');
var user = manager.getUser('John');
console.log('User:', user);

var data = [1, -2, 3, -4, 5];
var processed = processData(data);
console.log('Processed:', processed);

// Call async function without proper handling
fetchUserData(123);
