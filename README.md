# suitesquid.com

The one-page download website for [ERISA Suite](https://github.com/lindenaaron1/erisa-suite), [Sales Suite](https://github.com/lindenaaron1/sales-suite) and [Archive Suite](https://github.com/lindenaaron1/archive-suite).

`index.html` is the finished page, served by GitHub Pages. It is built from `src/page.html` and the instruction sheets in the three repositories. To rebuild it after they change:

    pip install markdown
    python3 src/build.py <folder with clones of the three repositories> index.html
