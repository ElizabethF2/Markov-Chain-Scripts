import random, time, re, urllib

SentenceStart = '[SentenceStart]'
SentenceEnd = '[SentenceEnd]'

max_phrase_length = 5
vocabulary = {}

def train(sentence):
  sentence = sentence.replace('.',' . ')
  sentence = sentence.replace('?',' ? ')
  sentence = sentence.replace('!',' ! ')
  sentence = sentence.replace('"',' " ')
  sentence = sentence.replace(',',' , ')
  sentence = sentence.replace('(',' ( ')
  sentence = sentence.replace(')',' ) ')

  sentence = SentenceStart + ' ' + sentence + ' ' + SentenceEnd

  c = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-=+\'".,?![]() '
  sentence = filter(lambda x: x in c, sentence).split()
  # sentence = [SentenceStart] + list(filter(lambda x: x in c, sentence)) + [SentenceEnd]

  for phrase_length in xrange(1, max_phrase_length+1):
    if phrase_length not in vocabulary:
      vocabulary[phrase_length] = {}

    for i in xrange(phrase_length-1, len(sentence) - 1):
      current_word = ' '.join(sentence[i+1-phrase_length:i+1])
      next_word = sentence[i+1]

      if current_word not in vocabulary[phrase_length]:
        vocabulary[phrase_length][current_word] = {}

      if next_word not in vocabulary[phrase_length][current_word]:
        vocabulary[phrase_length][current_word][next_word] = 1
      else:
        vocabulary[phrase_length][current_word][next_word] += 1

def generate(in_sentence=None):
  sentence = [SentenceStart]
  if in_sentence is not None:
    sentence.extend(in_sentence.split())

  while sentence[-1:][0] != SentenceEnd:
    sentence_length = len(sentence)
    for phrase_length in xrange(max_phrase_length, 0, -1):
      try:
        next_words = vocabulary[phrase_length][' '.join(sentence[-phrase_length:])]
        rnd = random.random()*sum(next_words.values())
        for word, weight in next_words.iteritems():
          rnd -= weight
          if rnd < 0:
            sentence.append(word)
            break
      except KeyError:
        continue

      if len(sentence) != sentence_length:
        break

  sentence = ' '.join(sentence[1:-1])
  sentence = sentence.replace(' ?','?')
  sentence = sentence.replace(' !','!')
  sentence = sentence.replace('( ','(')
  sentence = sentence.replace(' )',')')

  sentence = re.sub(r'\"\s(([^";])+)\s\"', r'"\1"', sentence)
  sentence = sentence.replace(' .','.')
  sentence = re.sub(r'(?:\d)\.\s(?:\d)', '.', sentence)
  sentence = sentence.replace(' ,',',')
  sentence = re.sub(r'(\d,)(\s)(?=\d\d\d[^\d;])', r'\1', sentence)

  return sentence

start = time.time()
with open('in.txt','r') as f:
  sentences = f.read().split('\n')
  for sentence in sentences:
    train(sentence)
print ':: Training vocabulary took ' + str(round(time.time()-start,3)) + ' second(s). ::\n'

for x in xrange(30):
  print generate() + '\n'

# while True:
  # partial_sentence = raw_input('> ')
  # if partial_sentence == '':
    # break
  # print generate(partial_sentence)

