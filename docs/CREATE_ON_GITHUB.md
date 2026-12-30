# Publish to the Simple Minds Studios organization

The connected GitHub tools can write files to an **existing** repository but cannot create a new repository. Create the organization repository first using GitHub's repository creation form.

1. Sign into GitHub and open: https://github.com/organizations/Simple-Minds-Studios/repositories/new
2. Owner: `Simple-Minds-Studios`; repository: `universal-flora`.
3. Description: `A Botanical Atlas in the Wider Frame — regional flora, morphological echoes, and cosmic counterparts.`
4. Choose visibility according to studio publication intent. The expansion contains 179 unreviewed editorial proposals; keep that caveat if public.
5. Leave 'Add a README', `.gitignore`, and license **unchecked**, so the remote starts empty and the first push succeeds.
6. Extract this ZIP on your Mac. In Terminal, navigate into the extracted `universal-flora-repository` folder and run:

```sh
git init -b main
git add .
git commit -m "Initialize Universal Flora regional botanical atlas"
git remote add origin https://github.com/Simple-Minds-Studios/universal-flora.git
git push -u origin main
```

You may need to sign into GitHub through an existing credential manager. Do not paste access tokens into chat. A custom license and image usage permissions should be selected explicitly after review.
