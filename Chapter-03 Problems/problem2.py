letter = '''Dear <|Name|>,
you are selected! 
<|Date|> '''

print(letter.replace("<|Name|>", "Omkar").replace("<|Date|>", "02 Jan 2027"))