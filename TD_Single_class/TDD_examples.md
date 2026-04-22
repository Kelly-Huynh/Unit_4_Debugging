Creating Examples for Single-Class Programs

# Instead of an example like this:

extract_uppercase("hello WORLD") => ["WORLD"]

# We will need to create examples of the behaviour of the class, like this:

# When an order is created with an address
# The address is reflected in the address attribute
order = Order("123 Fake Street")
assert order.address == "123 Fake Street"

# When we add two valid items to the order
# And we format the order note
# It returns a string with the address and the items
order = Order("123 Fake Street")
order.add_item("Chair")
order.add_item("Moisturiser")
assert order.format_note() == "Order for 123 Fake Street: Chair, Moisturiser"
