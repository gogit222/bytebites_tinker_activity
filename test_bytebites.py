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
    
    def getTotalSpent(self):
        """Calculate total amount spent across all purchases.
        
        Returns:
            float: Sum of all transaction totals. Returns 0.0 if no purchase history.
        """
        return sum(transaction.computeTotal() for transaction in self.purchaseHistory)
    
    def getAverageTransactionValue(self):
        """Calculate the average value of a transaction.
        
        Returns:
            float: Mean transaction total. Returns 0.0 if no purchase history.
        """
        if not self.purchaseHistory:
            return 0.0
        return self.getTotalSpent() / len(self.purchaseHistory)
    
    def getTotalItemsPurchased(self):
        """Calculate total number of items bought across all transactions.
        
        Returns:
            int: Total count of all items in all transactions. Returns 0 if no purchase history.
        """
        return sum(len(transaction.selectedItems) for transaction in self.purchaseHistory)
    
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
    
    def getHighestPricedItem(self):
        """Get the most expensive item in this transaction.
        
        Returns:
            Food: The Food object with the highest price, or None if transaction is empty.
        """
        if not self.selectedItems:
            return None
        return max(self.selectedItems, key=lambda item: item.price)
    
    def sortItemsByPrice(self, ascending=True):
        """Return items sorted by price.
        
        Does not modify the original selectedItems list.
        
        Args:
            ascending (bool, optional): If True, sort low to high. If False, high to low. Defaults to True.
            
        Returns:
            list: A new list of Food objects sorted by price.
        """
        return sorted(self.selectedItems, key=lambda item: item.price, reverse=not ascending)
    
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
    
    def searchByName(self, name_query):
        """Search menu items by name.
        
        Searches for items whose name contains the query string (case-insensitive).
        
        Args:
            name_query (str): The search term to match in food names.
            
        Returns:
            list: A list of Food objects whose names contain the search term.
        """
        query_lower = name_query.lower()
        return [item for item in self.items if query_lower in item.name.lower()]
    
    def sortByName(self):
        """Return menu items sorted alphabetically by name.
        
        Does not modify the original items list.
        
        Returns:
            list: A new list of Food objects sorted by name (A-Z).
        """
        return sorted(self.items, key=lambda item: item.name.lower())
    
    def getCategoryStats(self):
        """Get statistics aggregated by category.
        
        Returns:
            dict: Dictionary with category names as keys, and dicts with 'count' and 'avg_price' as values.
                  Returns empty dict if menu is empty.
        """
        if not self.items:
            return {}
        
        stats = {}
        for item in self.items:
            category = item.category
            if category not in stats:
                stats[category] = {'items': [], 'count': 0, 'total_price': 0.0}
            stats[category]['items'].append(item)
            stats[category]['count'] += 1
            stats[category]['total_price'] += item.price
        
        # Convert to final format with average price
        result = {}
        for category, data in stats.items():
            result[category] = {
                'count': data['count'],
                'avg_price': data['total_price'] / data['count'] if data['count'] > 0 else 0.0
            }
        
        return result
    
    def __repr__(self):
        """Return a string representation of the Menu."""
        return f"Menu(items={len(self.items)})"






