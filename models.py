"""Models for the ByteBites application."""


class Food:
    """Food items available in the restaurant.
    
    Attributes:
        name (str): The name of the food item.
        price (float): The price of the food item (must be > 0).
        category (str): The category of the food item (e.g., "Drinks", "Desserts").
        popularityRating (int): The popularity rating of the food item.
    """
    
    def __init__(self, name, price, category, popularityRating):
        """Initialize a Food item.
        
        Args:
            name (str): The name of the food item.
            price (float): The price of the food item.
            category (str): The category of the food item.
            popularityRating (int): The popularity rating of the food item.
            
        Raises:
            ValueError: If price is not positive.
        """
        if price <= 0:
            raise ValueError("Price must be greater than 0")
        
        self.name = name
        self.price = price
        self.category = category
        self.popularityRating = popularityRating
    
    def __repr__(self):
        """Return a string representation of the Food item."""
        return f"Food(name='{self.name}', price={self.price}, category='{self.category}', rating={self.popularityRating})"


class Customer:
    """Customer who orders food from the restaurant.
    
    Attributes:
        name (str): The customer's name.
        purchaseHistory (list): List of Transaction objects representing past purchases.
    """
    
    def __init__(self, name):
        """Initialize a Customer.
        
        Args:
            name (str): The customer's name.
        """
        self.name = name
        self.purchaseHistory = []
    
    def addTransaction(self, transaction):
        """Add a transaction to the customer's purchase history.
        
        Args:
            transaction (Transaction): The transaction to add.
        """
        self.purchaseHistory.append(transaction)
    
    def isVerifiedUser(self):
        """Check if the customer is a verified user.
        
        A customer is verified if they have made at least one purchase.
        
        Returns:
            bool: True if the customer has purchase history, False otherwise.
        """
        return len(self.purchaseHistory) > 0
    
    def __repr__(self):
        """Return a string representation of the Customer."""
        return f"Customer(name='{self.name}', purchases={len(self.purchaseHistory)})"


class Transaction:
    """Represents a transaction made by a customer.
    
    A transaction groups food items selected together and can compute the total cost.
    
    Attributes:
        selectedItems (list): List of Food objects in this transaction.
    """
    
    def __init__(self, selectedItems=None):
        """Initialize a Transaction.
        
        Args:
            selectedItems (list, optional): List of Food objects to initialize with. Defaults to empty list.
        """
        self.selectedItems = selectedItems if selectedItems is not None else []
    
    def addItem(self, food):
        """Add a food item to the transaction.
        
        Args:
            food (Food): The Food item to add.
        """
        self.selectedItems.append(food)
    
    def computeTotal(self):
        """Compute the total cost of all items in the transaction.
        
        Returns:
            float: The sum of prices of all items in selectedItems. Returns 0.0 if empty.
        """
        return sum(item.price for item in self.selectedItems)
    
    def __repr__(self):
        """Return a string representation of the Transaction."""
        return f"Transaction(items={len(self.selectedItems)}, total={self.computeTotal():.2f})"


class Menu:
    """Menu that lists the available food items.
    
    The menu holds a collection of food items and provides filtering capabilities.
    
    Attributes:
        items (list): List of Food objects available on the menu.
    """
    
    def __init__(self, items=None):
        """Initialize a Menu.
        
        Args:
            items (list, optional): List of Food objects to initialize with. Defaults to empty list.
        """
        self.items = items if items is not None else []
    
    def addItem(self, food):
        """Add a food item to the menu.
        
        Args:
            food (Food): The Food item to add.
        """
        self.items.append(food)
    
    def filterByCategory(self, category):
        """Filter menu items by category.
        
        Filtering is case-insensitive.
        
        Args:
            category (str): The category to filter by.
            
        Returns:
            list: A list of Food objects matching the specified category.
        """
        return [item for item in self.items if item.category.lower() == category.lower()]
    
    def __repr__(self):
        """Return a string representation of the Menu."""
        return f"Menu(items={len(self.items)})"



