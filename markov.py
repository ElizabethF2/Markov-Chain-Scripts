import random

SentenceStart = '[SentenceStart]'
SentenceEnd = '[SentenceEnd]'

vocabulary = {}

def train(sentence):
  sentence = sentence.replace('.',' .')
  sentence = sentence.replace('?',' ?')
  sentence = sentence.replace('!',' !')
  sentence = sentence.replace('"',' " ')
  sentence = sentence.replace(',',' ,')
  sentence = sentence.replace('(',' ( ')
  sentence = sentence.replace(')',' ) ')

  sentence = SentenceStart + ' ' + sentence + ' ' + SentenceEnd

  c = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-=+\'".,?![]() '
  sentence = filter(lambda x: x in c, sentence).split()

  for i in xrange(len(sentence) - 1):
    current_word = sentence[i]
    next_word = sentence[i+1]

    if current_word not in vocabulary:
      vocabulary[current_word] = {}

    if next_word not in vocabulary[current_word]:
      vocabulary[current_word][next_word] = 1
    else:
      vocabulary[current_word][next_word] += 1

def generate():
  sentence = ''
  current_word = SentenceStart

  while current_word != SentenceEnd:
    if current_word != SentenceStart:
      sentence += current_word + ' '

    next_words = vocabulary[current_word]
    rnd = random.random()*sum(next_words.values())
    for word, weight in next_words.iteritems():
      rnd -= weight
      if rnd < 0:
        current_word = word
        break

  sentence = sentence.replace(' .','.')
  sentence = sentence.replace(' ?','?')
  sentence = sentence.replace(' !','!')
  sentence = sentence.replace(' "','"')
  sentence = sentence.replace(' ,',',')
  sentence = sentence.replace('( ','(')
  sentence = sentence.replace(' )',')')

  return sentence


with open('in.txt','r') as f:
  sentences = f.read().split('\n')
  for sentence in sentences:
    train(sentence)

# print vocabulary

txt = ''
for x in xrange(8):
  txt += '     '
  for x in xrange(int(random.random()*10)+8):
    txt += generate()
  txt += '\n\n'

print txt

