"""
Implementation of the Inflector in Ruby that transforms words from singular to plural,
class names to table names, modularized class names to ones without, and class names to foreign keys.
"""
import re
from typing import List, Tuple


class Inflector:
    """
    Implementation of the Inflector in Ruby that transforms words from singular to plural,
    class names to table names, modularized class names to ones without, and class names to foreign keys.
    """
    
    def __init__(self):
        """Initialize the Inflector with default rules."""
        self._plurals: List[Tuple[str, str]] = []
        self._singulars: List[Tuple[str, str]] = []
        self._uncountables: List[str] = []
        
        self._initialize_rules()
    
    def _initialize_rules(self):
        """Initialize plural, singular, and uncountable rules."""
        # Plural rules
        self.add_plural(r"$", "s")
        self.add_plural(r"s$", "s")
        self.add_plural(r"(ax|test)is$", r"\1es")
        self.add_plural(r"(octop|vir)us$", r"\1i")
        self.add_plural(r"(alias|status)$", r"\1es")
        self.add_plural(r"(bu)s$", r"\1ses")
        self.add_plural(r"(buffal|tomat)o$", r"\1oes")
        self.add_plural(r"([ti])um$", r"\1a")
        self.add_plural(r"sis$", "ses")
        self.add_plural(r"(?:([^f])fe|([lr])f)$", r"\1\2ves")
        self.add_plural(r"(hive)$", r"\1s")
        self.add_plural(r"([^aeiouy]|qu)y$", r"\1ies")
        self.add_plural(r"(x|ch|ss|sh)$", r"\1es")
        self.add_plural(r"(matr|vert|ind)ix|ex$", r"\1ices")
        self.add_plural(r"([m|l])ouse$", r"\1ice")
        self.add_plural(r"^(ox)$", r"\1en")
        self.add_plural(r"(quiz)$", r"\1zes")
        
        # Singular rules
        self.add_singular(r"s$", "")
        self.add_singular(r"(n)ews$", r"\1ews")
        self.add_singular(r"([ti])a$", r"\1um")
        self.add_singular(r"((a)naly|(b)a|(d)iagno|(p)arenthe|(p)rogno|(s)ynop|(t)he)ses$", r"\1\2sis")
        self.add_singular(r"(^analy)ses$", r"\1sis")
        self.add_singular(r"([^f])ves$", r"\1fe")
        self.add_singular(r"(hive)s$", r"\1")
        self.add_singular(r"(tive)s$", r"\1")
        self.add_singular(r"([lr])ves$", r"\1f")
        self.add_singular(r"([^aeiouy]|qu)ies$", r"\1y")
        self.add_singular(r"(s)eries$", r"\1eries")
        self.add_singular(r"(m)ovies$", r"\1ovie")
        self.add_singular(r"(x|ch|ss|sh)es$", r"\1")
        self.add_singular(r"([m|l])ice$", r"\1ouse")
        self.add_singular(r"(bus)es$", r"\1")
        self.add_singular(r"(o)es$", r"\1")
        self.add_singular(r"(shoe)s$", r"\1")
        self.add_singular(r"(cris|ax|test)es$", r"\1is")
        self.add_singular(r"(octop|vir)i$", r"\1us")
        self.add_singular(r"(alias|status)es$", r"\1")
        self.add_singular(r"^(ox)en", r"\1")
        self.add_singular(r"(vert|ind)ices$", r"\1ex")
        self.add_singular(r"(matr)ices$", r"\1ix")
        self.add_singular(r"(quiz)zes$", r"\1")
        
        # Irregular words
        self.add_irregular("person", "people")
        self.add_irregular("man", "men")
        self.add_irregular("child", "children")
        self.add_irregular("sex", "sexes")
        self.add_irregular("move", "moves")
        
        # Uncountable words
        self.add_uncountable("equipment")
        self.add_uncountable("information")
        self.add_uncountable("rice")
        self.add_uncountable("money")
        self.add_uncountable("species")
        self.add_uncountable("series")
        self.add_uncountable("fish")
        self.add_uncountable("sheep")
    
    def add_plural(self, rule: str, replacement: str):
        """
        Add a plural rule.
        
        Args:
            rule: The regex rule.
            replacement: The replacement string.
        """
        self._plurals.insert(0, (rule, replacement))
    
    def add_singular(self, rule: str, replacement: str):
        """
        Add a singular rule.
        
        Args:
            rule: The regex rule.
            replacement: The replacement string.
        """
        self._singulars.insert(0, (rule, replacement))
    
    def add_irregular(self, singular: str, plural: str):
        """
        Add an irregular word.
        
        Args:
            singular: The singular form.
            plural: The plural form.
        """
        self.add_plural(f"({singular[0]}){singular[1:]}", f"\\1{plural[1:]}")
        self.add_singular(f"({plural[0]}){plural[1:]}", f"\\1{singular[1:]}")
    
    def add_uncountable(self, word: str):
        """
        Add an uncountable word.
        
        Args:
            word: The uncountable word.
        """
        self._uncountables.append(word.lower())
    
    def pluralize(self, word: str) -> str:
        """
        Convert a word to its plural form.
        
        Args:
            word: The word to pluralize.
            
        Returns:
            The pluralized word.
        """
        if not word or word.lower() in self._uncountables:
            return word
        
        for rule, replacement in self._plurals:
            if re.search(rule, word, re.IGNORECASE):
                return re.sub(rule, replacement, word, flags=re.IGNORECASE)
        
        return word
    
    def singularize(self, word: str) -> str:
        """
        Convert a word to its singular form.
        
        Args:
            word: The word to singularize.
            
        Returns:
            The singularized word.
        """
        if not word or word.lower() in self._uncountables:
            return word
        
        for rule, replacement in self._singulars:
            if re.search(rule, word, re.IGNORECASE):
                return re.sub(rule, replacement, word, flags=re.IGNORECASE)
        
        return word
    
    def camelize(self, word: str, uppercase_first_letter: bool = True) -> str:
        """
        Convert a word to camel case.
        
        Args:
            word: The word to camelize.
            uppercase_first_letter: Whether to uppercase the first letter.
            
        Returns:
            The camelized word.
        """
        if not word:
            return word
        
        # Replace underscores with spaces and capitalize each word
        parts = word.split('_')
        result = ''.join(part.capitalize() for part in parts)
        
        if not uppercase_first_letter and result:
            result = result[0].lower() + result[1:]
        
        return result
    
    def underscore(self, word: str) -> str:
        """
        Convert a camel case word to underscores.
        
        Args:
            word: The word to underscore.
            
        Returns:
            The underscored word.
        """
        if not word:
            return word
        
        # Insert underscores before capital letters
        s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', word)
        s2 = re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1)
        return s2.lower()
    
    def humanize(self, word: str) -> str:
        """
        Convert a word to human readable format.
        
        Args:
            word: The word to humanize.
            
        Returns:
            The humanized word.
        """
        if not word:
            return word
        
        # Replace underscores with spaces and capitalize
        return word.replace('_', ' ').capitalize()
    
    def titleize(self, word: str) -> str:
        """
        Convert a word to title case.
        
        Args:
            word: The word to titleize.
            
        Returns:
            The titleized word.
        """
        if not word:
            return word
        
        return ' '.join(part.capitalize() for part in word.split('_'))


# Global inflector instance
_inflector = Inflector()


def pluralize(word: str) -> str:
    """Convert a word to its plural form."""
    return _inflector.pluralize(word)


def singularize(word: str) -> str:
    """Convert a word to its singular form."""
    return _inflector.singularize(word)


def camelize(word: str, uppercase_first_letter: bool = True) -> str:
    """Convert a word to camel case."""
    return _inflector.camelize(word, uppercase_first_letter)


def underscore(word: str) -> str:
    """Convert a camel case word to underscores."""
    return _inflector.underscore(word)


def humanize(word: str) -> str:
    """Convert a word to human readable format."""
    return _inflector.humanize(word)


def titleize(word: str) -> str:
    """Convert a word to title case."""
    return _inflector.titleize(word)
