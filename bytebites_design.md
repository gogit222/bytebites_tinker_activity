ClassDiagram
    class Customer {
        -String name
        -List~Transaction~ purchaseHistory
        +isVerifiedUser() boolean
        +addTransaction(Transaction t) void
    }

    class Food {
        -String name
        -double price
        -String category
        -int popularityRating
    }

    class Menu {
        -List~Food~ items
        +filterByCategory(String category) List~Food~
    }

    class Transaction {
        -List~Food~ selectedItems
        +computeTotal() double
    }

    Customer "1" --> "*" Transaction : purchaseHistory
    Transaction "*" --> "*" Food : selectedItems
    Menu "1" o-- "*" Food : items
```
