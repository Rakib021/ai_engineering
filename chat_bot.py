
def bot(message):
  answer ='bot: Hello. How can I help You? '
  return answer
def main():
  user_input =input('Ask Something :  ')
  bot_answer = bot (user_input)
  print(bot_answer)
  

if __name__=='__main__':
  main()