import random, time, re, httplib, urllib

SentenceStart = '[SentenceStart]'
SentenceEnd = '[SentenceEnd]'

max_phrase_length = 3
corpus = ''

def read(text):
  global corpus

  text = text.replace('.',' . ')
  text = text.replace('?',' ? ')
  text = text.replace('!',' ! ')
  text = text.replace('"',' " ')
  text = text.replace(',',' , ')
  text = text.replace('(',' ( ')
  text = text.replace(')',' ) ')

  text = SentenceStart + ' ' + text.replace('\n', ' ' + SentenceEnd + ' ' + SentenceStart + ' ') + ' ' + SentenceEnd + ' '
  text = re.sub(r'\s+', ' ', text)

  c = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-=+\'".,?![]() '
  corpus = filter(lambda x: x in c, text)

def generate(in_sentence=None):
  sentence = [SentenceStart]
  if in_sentence is not None:
    sentence.extend(in_sentence.split())

  while sentence[-1:][0] != SentenceEnd:
    next_words = []
    for phrase_length in xrange(max_phrase_length, 0, -1):
      if len(sentence) < phrase_length:
        continue

      idx = 0
      search_phrase = ' '.join(sentence[-phrase_length:]) + ' '
      # print str(phrase_length) + '   >' + search_phrase + '<'
      while True:
        idx = corpus.find(search_phrase, idx)
        if idx != -1:
          idx += len(search_phrase)
          end = corpus.find(' ', idx)
          word = corpus[idx:end]
          next_words.append(word)
        else:
          break

      if len(next_words) > 0:
        break

    # import sys; sys.stdout.write(str(phrase_length)+' ') ; sys.stdout.flush()
    sentence.append(random.choice(next_words))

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
  read(f.read())
print ':: Reading corpus took ' + str(round(time.time()-start,3)) + ' second(s). ::\n'

for x in xrange(30):
  print generate() + '\n'

# while True:
  # partial_sentence = raw_input('> ')
  # if partial_sentence == '':
    # break
  # print generate(partial_sentence)

