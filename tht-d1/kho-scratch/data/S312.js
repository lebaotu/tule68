makeLesson("S312", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "Màu",
        1
      ],
      [
        "say",
        "Kéo giỏ"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "either",
        [
          "=",
          [
            "var",
            "Màu"
          ],
          1
        ],
        [
          [
            "say",
            "Chín"
          ],
          [
            "send",
            "Giữ"
          ]
        ],
        [
          [
            "say",
            "Bỏ"
          ]
        ]
      ]
    ],
    [
      2,
      [
        "receive",
        "Giữ"
      ],
      [
        "wear",
        "Hai"
      ]
    ],
    [
      1,
      [
        "flag"
      ]
    ]
  ],
  "vars": [
    "Màu"
  ],
  "lists": {},
  "bugs": [
    {
      "path": [
        0,
        2
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Màu",
        2
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Màu": 1,
    "say": "Chín",
    "x": -40,
    "startX": -40
  },
  "hint": "Đổi quả đầu:Đổi màu quả từ 1 thành 2.",
  "positions": [
    [
      -40,
      0
    ],
    [
      80,
      20
    ],
    [
      10,
      -30
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    48
  ],
  "layers": [
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm giỏ. Quả màu 1 là chín và được giữ. Quả màu 2 là xanh và bị bỏ.",
    "call": "Giỏ chỉ giữ quả chín",
    "alt": 4
  }
});
