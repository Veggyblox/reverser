import pygame
import re
import sys

pygame.init()
pygame.display.set_caption("Word Reverser (pygame)")
WIDTH, HEIGHT = 900, 240
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
BG_COLOR = pygame.Color("#222222")
BOX_COLOR = pygame.Color("#ffffff")
TEXT_COLOR = pygame.Color("#ffffff")
INPUT_BG = pygame.Color("#333333")
RESULT_BG = pygame.Color("#111111")
ACCENT = pygame.Color("#2fa4ff")
FONT = pygame.font.SysFont(None, 28)
SMALL = pygame.font.SysFont(None, 20)


class WordReverser:
    """Reverse words in a string; preserve exact spaces if requested."""
    @staticmethod
    def reverse(s: str, preserve_spaces: bool = False) -> str:
        if s is None:
            return s
        if not preserve_spaces:
            parts = s.split()
            return ' '.join(parts[::-1])
        tokens = re.findall(r'\S+|\s+', s)
        words = [t for t in tokens if not t.isspace()]
        words.reverse()
        it = iter(words)
        return ''.join(next(it) if not t.isspace() else t for t in tokens)


def render_text(surface, text, pos, font, color, max_width=None):
    """Simple renderer that clips if text too wide."""
    txt = font.render(text, True, color)
    if max_width:
        clipped = txt
        if txt.get_width() > max_width:
            # create clipped surface
            clipped = pygame.Surface((max_width, txt.get_height()), pygame.SRCALPHA)
            clipped.blit(txt, (0, 0))
        surface.blit(clipped, pos)
    else:
        surface.blit(txt, pos)


def main():
    clock = pygame.time.Clock()
    input_rect = pygame.Rect(20, 40, WIDTH - 40, 40)
    result_rect = pygame.Rect(20, 120, WIDTH - 40, 60)
    checkbox_rect = pygame.Rect(20, 95, 18, 18)
    preserve = False
    active = True
    text = ""
    cursor_visible = True
    cursor_timer = 0

    instructions = "Type text below. Toggle 'Preserve spaces' checkbox. Reversed output updates live."

    running = True
    while running:
        dt = clock.tick(60)
        cursor_timer += dt
        if cursor_timer >= 500:
            cursor_timer = 0
            cursor_visible = not cursor_visible

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key in (pygame.K_BACKSPACE,):
                    text = text[:-1]
                elif event.key == pygame.K_RETURN:
                    # on Enter do nothing special (live update already)
                    pass
                elif event.key == pygame.K_TAB:
                    text += "    "
                else:
                    # add printable characters only
                    if event.unicode:
                        text += event.unicode
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if checkbox_rect.collidepoint(event.pos):
                    preserve = not preserve

        reversed_text = WordReverser.reverse(text, preserve_spaces=preserve)

        SCREEN.fill(BG_COLOR)

        # Header
        render_text(SCREEN, "Word Reverser (word-by-word) - pygame", (20, 8), FONT, ACCENT)

        # Instructions
        render_text(SCREEN, instructions, (20, HEIGHT - 30), SMALL, pygame.Color("#bbbbbb"))

        # Input box
        pygame.draw.rect(SCREEN, INPUT_BG, input_rect, border_radius=4)
        pygame.draw.rect(SCREEN, BOX_COLOR, input_rect, 2, border_radius=4)
        render_text(SCREEN, "Input:", (24, 12 + 40), SMALL, pygame.Color("#cccccc"))
        # show input text with cursor
        display_text = text
        if cursor_visible:
            display_text = text + "|"
        render_text(SCREEN, display_text, (input_rect.x + 8, input_rect.y + 8), FONT, TEXT_COLOR, max_width=input_rect.w - 16)

        # Preserve checkbox and label
        pygame.draw.rect(SCREEN, BOX_COLOR, checkbox_rect, 2)
        if preserve:
            inner = checkbox_rect.inflate(-6, -6)
            pygame.draw.rect(SCREEN, ACCENT, inner)
        render_text(SCREEN, "Preserve spaces (keeps exact whitespace layout)", (checkbox_rect.right + 8, checkbox_rect.y - 2), SMALL, pygame.Color("#dddddd"))

        # Result box
        pygame.draw.rect(SCREEN, RESULT_BG, result_rect, border_radius=4)
        pygame.draw.rect(SCREEN, BOX_COLOR, result_rect, 2, border_radius=4)
        render_text(SCREEN, "Reversed:", (result_rect.x + 8, result_rect.y - 20), SMALL, pygame.Color("#cccccc"))
        render_text(SCREEN, reversed_text, (result_rect.x + 8, result_rect.y + 8), FONT, TEXT_COLOR, max_width=result_rect.w - 16)

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
