// Keep old shared filter URLs useful when synonymous tags are consolidated.
export const tagAliases=Object.freeze({
 'exact-count':'exact-counting',
 'exact-subclass':'subclasses',
 construction:'constructions',
 'euler-product':'euler-products',
 'finite-image':'finite-images',
 'generating-function':'generating-functions',
 'normal-form':'normal-forms'
});
export const canonicalTag=tag=>Object.hasOwn(tagAliases,tag)?tagAliases[tag]:tag;
