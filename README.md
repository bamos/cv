This repo contains the source for my CV:

+ [generate.py](generate.py) creates a [website](http://bamos.github.io)
  and [PDF](http://bamos.github.io/cv.pdf)
  from a shared [YAML source](cv.yaml)
  by using Jinja templates.
+ The publications are rendered from a single
  [BibTeX](publications/all.bib) file.
  The abstracts are displayed in the website output
  and the selected publications here are highlighted.
+ The [YAML source](cv.yaml) links to all author websites,
  which will automatically be added to the
  publication lists in the website and PDF.
+ GitHub stars are automatically scraped and cached on disk.


# Building and running
Install the Python dependencies in a local environment:

```sh
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

`make` will call [generate.py](generate.py) and
build the LaTeX documents with `latexmk` and `biber`.
The Makefile can also:

1. Stage to my website with `make stage`,
2. Start a local jekyll server of my website with updated
  documents with `make jekyll`, and
3. Push updated documents to my website with `make push`.

Set `WEBSITE_DIR` to use a different checkout for both publication thumbnails
and generated files. For example, run `make stage WEBSITE_DIR="$HOME/www"`
and use the same option with `make push`. The default is `$HOME/repos/website`.

Before `make push`, commit and push all changes in this CV repository.
The command refuses to publish if there are uncommitted or untracked files,
or if the current commit is not on the branch's remote upstream. It fetches
the upstream branch to verify this before building or staging the website.

# What to modify
Change the content in `cv.yaml`.
The informal biography is in `about`, and the formal biography is in
`about_formal` immediately below it. Both support website markup; the formal
biography uses Markdown links. Generation writes `build/cv.md` and `build/bio.md`.
The homepage includes the generated bio so its Formal switch and the standalone
bio page use the same text.

`make stage-md` copies both Markdown files to the website. `make stage` also
updates the PDF. The homepage tabs, section containers, abstract buttons, image
labels, and search-snippet exclusions are generated here. The website repository
owns the layouts, styles, JavaScript, and photos; staging leaves those files intact.
Edit the YAML, templates, or generator rather than the generated website files.

The website's Presentations section uses the shared presentation list through
its `presentations.html` include. The chronological talk and venue history in
`cv.yaml` is still rendered in the PDF CV, using the LaTeX Talks template.

Publication venues in BibTeX's `_venue` field should omit the publication year.
The website and PDF append `year` automatically and fail generation if that year
also appears in `_venue`. Leave `_venue` empty to display just the year.
Every publication must have a nonempty `abstract` field. Website and PDF
generation reject missing, empty, or whitespace-only abstracts and identify the
publication that needs fixing.

Publication resource links use `codeurl`, `dataurl`, `slidesurl`, and `talkurl`
fields in BibTeX. Both the website and PDF render the corresponding code, data,
slides, and talk links; use `dataurl` for dataset repositories.

Paper awards are maintained in its `honors` list. Give an award a unique `id`
(for example, `informs-ics-2026`), then reference it in a publication's BibTeX
entry with `awards={informs-ics-2026}`. Multiple IDs can be separated by commas.
The website and PDF show each referenced award in an outlined trophy box below
the paper's venue, at the same text size, using the title and URL from Honors & Awards. Update the
award's title or URL only in `cv.yaml`; unknown or duplicate IDs fail generation.
An optional `venue` adds "at [venue]" in Honors & Awards, while the paper's
badge uses just the title to avoid repeating its venue.

You should also look through the template files to make sure there isn't any
special-case code that needs to be modified.
The PDF build fails if an entry in Education, Positions, Honors & Awards, Code,
Talks, Interns and Students, Professional Activities, Teaching, or Skills
exceeds its line width. The error identifies the section and entry number.
Award descriptions wrap as justified paragraphs under the title and year.

For team-authored reports, an optional `_author_display` BibTeX field overrides
the author line in the website and PDF while preserving the citation's `author`
field. Use LaTeX formatting, as in `cv.yaml`; for example,
`_author_display={\href{https://reflection.ai/}{Reflection Team}}`.
The `Makefile` can also start a Jekyll server and push the
new documents to another repository with `make jekyll` and `make push`.

## Warnings
1. Strings in `cv.yaml` should be LaTeX (though, the actual LaTeX formatting
   should be in the left in the templates as much as possible).
2. If you do include any new LaTeX commands, make sure that one of the
   `REPLACEMENTS` in `generate.py` converts them properly.
3. The LaTeX templates use modified Jinja delimiters to avoid overlaps with
   normal LaTeX. See `generate.py` for details.

# Other people using this code
You are welcome to use this code with or without attribution in the
documents you produce, and add a link back here if you want!

![](./images/websites.png)

+ [Alessandro Checco](https://alessandrochecco.github.io/)
+ [Alex Sludds](https://alexsludds.github.io/)
+ [Amara Dinesh Kumar](https://dineshresearch.github.io/)
+ [Boyo Chen](https://boyochen.github.io/)
+ [Chaitanya Ahuja](https://chahuja.com/) ([code](https://github.com/chahuja/cv))
+ [Chaitanya Bapat](https://chaibapchya.github.io/about)
+ [Chieh Hubert Lin (林杰)](https://hubert0527.github.io/)
+ [Colin Clement](http://www.cbclement.com/cv/) ([code](https://github.com/colinclement/cv))
+ [Daniel Schaefer](https://github.com/JohnAZoidberg/cv)
+ [David B. Lindell](https://davidlindell.com/) ([code](https://github.com/davelindell/cv))
+ [Emir Ceyani](https://ceyani.io/) ([code](https://github.com/emirceyani/cv))
+ [Franziska Meier](https://fmeier.github.io/)
+ [Guojin Chen](https://dekura.github.io/)
+ [Jean Nassar](https://github.com/masasin/resume)
+ [Joan Cano](https://joancano.github.io/)
+ [Juan Martín Loyola](https://jmloyola.github.io/cv/) ([code](https://github.com/jmloyola/cv))
+ [Jun Xiong](https://suredream.github.io/)
+ [Jérémie Lumbroso](https://github.com/jlumbroso/cv)
+ [Krishnaditya Kancharla](https://krishnakancharla.github.io/about)
+ [Lamin Juwara](https://laminjuwara.github.io) ([code](https://github.com/LaminJuwara/laminjuwara.github.io))
+ [Lizeth Joseline Fuentes Pérez](https://lizonly.github.io/cv/) ([code](https://github.com/lizOnly/cv))
+ [Marco Piccirilli](https://mpicci.github.io/)
+ [Matthew L. Bendall](https://github.com/mlbendall/cv)
+ [Murali Koppula](https://murali-koppula.github.io/)
+ [Nathan P. Lawrence]( https://nplawrence.com/cv/) ([code](https://github.com/NPLawrence/CV))
+ [Nazim Coskun](https://github.com/nazimcoskun/cv)
+ [Nicholas J. Loman](https://github.com/nickloman/cv)
+ [Nikos Doulaveras](https://github.com/niveras/BlogCV)
+ [Norman Kabir](https://github.com/nkabir/cv)
+ [Nurpeiis Baimukan](https://nurpeiis.github.io/)
+ [Olalekan Ogunmolu](https://scriptedonachip.com/)
+ [Pieter Vanderpol](https://github.com/petevdp/cv)
+ [Prachi Sudrik](https://prachisudrik.github.io/about)
+ [Pınar Demetçi](https://pinardemetci.github.io/)
+ [Qian Ge](https://conan7882.github.io/)
+ [Renan Souza](https://renansouza.org/) ([code](https://github.com/renan-souza/cv))
+ [Songlin Jiang](https://hollowman6.github.io/resume/)
+ [Stefan Doerr](https://github.com/stefdoerr/cv)
+ [Steve T.K. Jan](https://stevetkjan.github.io/)
+ [Swaminathan Gurumurthy](https://swami1995.github.io/)
+ [Vinayakumar Ravi](https://vinayakumarr.github.io/)
+ [Wen-Yen Chang](https://jwy-leo.github.io/)
+ [Wilka Carvalho](https://github.com/wcarvalho/cv)
+ [Yann-Aël Le Borgne](https://yannael.github.io/)
+ [You-Feng Wu](https://lilyo.github.io/)
