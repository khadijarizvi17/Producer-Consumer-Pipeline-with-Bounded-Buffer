
# Producer-Consumer Project
# Sequential Baseline Implementation

buffer = []

# Producer function
def producer():

    print("\n--- Producer Started ---")

    for i in range(1, 6):

        task = f"Task-{i}"

        buffer.append(task)

        print("Produced:", task)


# Consumer function
def consumer():

    print("\n--- Consumer Started ---")

    while len(buffer) > 0:

        task = buffer.pop(0)

        print("Consumed:", task)


# Main program
print("Producer-Consumer Sequential System")

producer()

consumer()

print("\nAll tasks completed!")
