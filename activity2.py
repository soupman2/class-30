class confidentialclass:
    __confidentialfile=4;
    
    def __confidentialmethod(self):
        print("this is in the confidential 'the class' class")

    def confidentialhello(self):
        print("confidential fle number is", confidentialclass.__confidentialfile)


unconfidentialhuman=confidentialclass()
unconfidentialhuman.confidentialhello()
unconfidentialhuman.__confidentialmethod()