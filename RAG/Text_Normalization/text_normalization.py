import re
class TextNormalization:
    def __init__(self,data):
        
        if type(data) == str:
            self.data=data
        else:
            print(" Invalid Data type")
               
    def remove_html_tags(self)->str:
        self.data=re.sub(r'</?[A-Za-z0-9]+>', ' ', self.data)
    def remove_urls(self)->str:
             
        self.data=re.sub(r'https?://www\.[a-zA-Z0-9]+\.[a-zA-Z0-9]{2,}', ' ', self.data)
    def lower_case(self)->str:
        self.data=self.data.lower()    
    def expand_contractions(self)->str:
        import contractions
        self.data=contractions.fix(self.data)    
    def handling_emojis(self)->str:
        import emoji
        try:
            option=int(input('''
            Select option
            Replace Emoji -option 1
            Text Emoji -option 2
            '''))
            if option == 1:
                self.data=emoji.replace_emoji(self.data,' ')
            elif option == 2:
                self.data=emoji.demojize(self.data)
            else:
                raise ValueError("Invalid Option")
                exit()    
        except Exception as e:
            print(f'Error: {e}')
            exit()        

    def correct_spelling(self)->str:
        from textblob import TextBlob
        self.data=str(TextBlob(self.data).correct()        )

    def remove_duplicate_sentences(self)->str:
            data=[]
            for sentence in self.data.split('\n\n'):
                if sentence not in data:
                    data.append(sentence)
            self.data=' '.join(data)    
    def remove_punctuation(self)->str:
        import string,re
        punc=string.punctuation
        self.data=re.sub(f'[{punc}]', '', self.data)
    def remove_whitespace(self)->str:
        self.data=re.sub(r'\s+',' ',self.data)    
    def tokenize(self)->str:
        import nltk
        from nltk.tokenize import word_tokenize,sent_tokenize
        nltk.download('punkt_tab')
        option=int(input('''
        select option
        word_tokenize-option 1
        sentence tokenize-option 2'''))
        if option==1:
            self.data=word_tokenize(self.data)
        elif option==2:
            self.data=sent_tokenize(self.data)
        else:
            print("invalid option")
            exit()        
