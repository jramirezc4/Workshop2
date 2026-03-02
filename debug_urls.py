import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','moviereviews.settings')

import news
print('news module:', news)
print('news.__file__', news.__file__)

# show raw contents of urls.py
path = os.path.join(os.path.dirname(news.__file__), 'urls.py')
print('urls path', path)
with open(path, 'rb') as f:
    data = f.read()
print('urls.py bytes:', data)
print('urls.py lines repr:')
for i, line in enumerate(data.splitlines(), start=1):
    print(i, repr(line))

import news.urls
print('news.urls module:', news.urls)
print('news.urls.__file__', news.urls.__file__)
print('has urlpatterns?', hasattr(news.urls, 'urlpatterns'))
print('urlpatterns type', type(getattr(news.urls, 'urlpatterns', None)))
print('urlpatterns value', getattr(news.urls, 'urlpatterns', None))
