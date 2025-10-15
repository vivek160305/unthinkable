// Sample Java code with various quality issues for demonstration

import java.util.*;

public class CodeReviewSample {
    // Poor naming and no access modifiers
    List<String> items = new ArrayList<>();
    
    // Method with poor structure
    public int calculateTotal(List<Integer> numbers) {
        int total = 0;
        for (int i = 0; i < numbers.size(); i++) {
            total += numbers.get(i);
        }
        return total;
    }
    
    // Class with poor encapsulation
    public static class UserManager {
        private Map<String, String> users;
        
        public UserManager() {
            users = new HashMap<>();
        }
        
        // Missing validation
        public void addUser(String name, String email) {
            users.put(name, email);
        }
        
        // No error handling
        public String getUser(String name) {
            return users.get(name);
        }
        
        // No existence check
        public void deleteUser(String name) {
            users.remove(name);
        }
    }
    
    // Poor exception handling
    public void processFile(String filename) {
        try {
            // Simulate file processing
            System.out.println("Processing: " + filename);
        } catch (Exception e) {
            // Generic exception handling
            System.out.println("Error occurred");
        }
    }
    
    // Method with too many responsibilities
    public void handleUserData(String data) {
        // Parse data
        String[] parts = data.split(",");
        String name = parts[0];
        String email = parts[1];
        
        // Validate data
        if (name.length() > 0 && email.contains("@")) {
            // Store data
            UserManager manager = new UserManager();
            manager.addUser(name, email);
            
            // Log data
            System.out.println("Added user: " + name);
            
            // Send notification
            System.out.println("Notification sent to: " + email);
        }
    }
    
    // Main method with poor structure
    public static void main(String[] args) {
        CodeReviewSample sample = new CodeReviewSample();
        
        List<Integer> numbers = Arrays.asList(1, 2, 3, 4, 5);
        int total = sample.calculateTotal(numbers);
        System.out.println("Total: " + total);
        
        UserManager manager = new UserManager();
        manager.addUser("John", "john@example.com");
        String user = manager.getUser("John");
        System.out.println("User: " + user);
        
        sample.handleUserData("Jane,jane@example.com");
        sample.processFile("test.txt");
    }
}
