#Single level inheritance

# class A:
#     def show(self):
#         print("this is fun A")

# class B(A):
#     pass

# ref = B()
# ref.show()

#Multi level inheritance

# class Paladin:
#     def __init__(self, username):
#         self.username = username

#     def walk(self):
#         print(f"{self.username} is moving forward")

#     def attack(self):
#         print(f"{self.username} swings a heavy sword")

#     def heal(self):
#         print(f"{self.username} uses divine light to heal the party!")
# hero=Paladin("Suresh_Hero")
# hero.walk()
# hero.attack()
# hero.heal()

#Multiple Inheritance


# Parent 1: Handles visual data
class ImageContent:
    def apply_filter(self):
        print("Applying 'Vintage' filter to the image...")


# Parent 2: Handles written data
class TextContent:
    def check_grammar(self):
        print("Scanning text for spelling errors...")


# Child Class: Inherits from both parents
class SocialMediaPost(ImageContent, TextContent):
    def upload(self):
        print("Post is now live on the feed!")


# Usage
my_post = SocialMediaPost()

# Inherited from TextContent
my_post.check_grammar()

# Inherited from ImageContent
my_post.apply_filter()

#Own method
my_post.upload()





